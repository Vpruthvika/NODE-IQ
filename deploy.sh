#!/bin/bash
# Mac/Linux only. Launches a NodeIQ VM (Multipass) and provisions it over an
# authenticated post-boot channel instead of embedding secrets in
# cloud-init user-data. On Windows, use setup-wsl.sh instead — WSL is
# already a real Linux environment, so there's no VM to launch.
#
# `multipass transfer` / `multipass exec` are multipass's built-in
# equivalents of scp/ssh — they carry the OpenAI key onto the VM
# directly, so it never sits in boot metadata. The repo itself is
# public, so cloning it needs no credentials at all.
#
# The OpenAI key is read from an interactive prompt, not a CLI argument —
# arguments end up in shell history and are visible to `ps` while the
# script runs; a `read -s` prompt avoids both.
#
# Usage:
#   ./deploy.sh [vm-name]

set -e

VM_NAME="${1:-NodeIQ}"

read -s -p "Enter OpenAI API Key: " OPENAI_API_KEY
echo

if [ -z "$OPENAI_API_KEY" ]; then
    echo "OpenAI API key cannot be empty"
    exit 1
fi

echo "Launching $VM_NAME..."
multipass launch 24.04 --name "$VM_NAME" --cloud-init - <<'CLOUDINIT'
#cloud-config

package_update: true
package_upgrade: true

packages:
  - python3
  - python3-pip
  - python3-venv
  - git
  - sysstat
  - stress
  - ufw
CLOUDINIT

echo "Waiting for the VM to accept commands..."
until multipass exec "$VM_NAME" -- true 2>/dev/null; do
    sleep 2
done

echo "Cloning the repo..."
multipass exec "$VM_NAME" -- git clone https://github.com/Vpruthvika/NODE-IQ.git /home/ubuntu/NodeIQ

echo "Writing the OpenAI API key onto the VM..."
multipass exec "$VM_NAME" -- bash -c "cat > /home/ubuntu/NodeIQ/.env <<'EOF'
OPENAI_API_KEY=$OPENAI_API_KEY
EOF"
multipass exec "$VM_NAME" -- chmod 600 /home/ubuntu/NodeIQ/.env

echo "Setting up the Python venv and installing dependencies..."
multipass exec "$VM_NAME" -- python3 -m venv /home/ubuntu/.nodeiq-venv
multipass exec "$VM_NAME" -- /home/ubuntu/.nodeiq-venv/bin/pip install --upgrade pip
multipass exec "$VM_NAME" -- /home/ubuntu/.nodeiq-venv/bin/pip install -r /home/ubuntu/NodeIQ/requirements.txt

echo "Creating the nodeiq launcher..."
multipass exec "$VM_NAME" -- bash -c 'sudo tee /usr/local/bin/nodeiq > /dev/null <<EOF
#!/bin/bash
cd /home/ubuntu/NodeIQ
source /home/ubuntu/.nodeiq-venv/bin/activate
python3 main.py
EOF'
multipass exec "$VM_NAME" -- sudo chmod +x /usr/local/bin/nodeiq

echo
echo "=========================================="
echo "  NodeIQ VM Ready"
echo "  Run: multipass shell $VM_NAME"
echo "  Then: nodeiq"
echo "=========================================="
