#!/bin/bash
# Provisions NodeIQ directly inside WSL (Windows Subsystem for Linux) — no
# VM to launch here, since WSL already is a real Linux environment. Run this
# from inside the cloned repo, in your WSL Ubuntu terminal.
#
# The OpenAI key is read from an interactive prompt, not a CLI argument —
# arguments end up in shell history and are visible to `ps` while the
# script runs; a `read -s` prompt avoids both.
#
# Usage:
#   ./setup-wsl.sh

set -e

read -s -p "Enter OpenAI API Key: " OPENAI_API_KEY
echo

if [ -z "$OPENAI_API_KEY" ]; then
    echo "OpenAI API key cannot be empty"
    exit 1
fi

REPO_DIR="$(pwd)"

echo "Installing system packages..."
sudo apt update
sudo apt install -y python3 python3-pip python3-venv sysstat ufw

echo "Writing the OpenAI API key..."
cat > .env <<EOF
OPENAI_API_KEY=$OPENAI_API_KEY
EOF
chmod 600 .env

echo "Setting up the Python venv and installing dependencies..."
python3 -m venv .venv
.venv/bin/pip install --upgrade pip
.venv/bin/pip install -r requirements.txt

echo "Creating the nodeiq launcher..."
sudo tee /usr/local/bin/nodeiq > /dev/null <<LAUNCHER
#!/bin/bash
cd "$REPO_DIR"
source "$REPO_DIR/.venv/bin/activate"
python3 main.py
LAUNCHER
sudo chmod +x /usr/local/bin/nodeiq

echo
echo "=========================================="
echo "  NodeIQ is ready"
echo "  Run: nodeiq"
echo "=========================================="
