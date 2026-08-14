# Running NodeIQ from Scratch

Complete walkthrough assuming a laptop with nothing preinstalled. See [README.md](README.md) for
what NodeIQ is and how it works — this file is only the steps to get it running.

NodeIQ's collectors shell out to Linux-only commands (`free`, `systemctl`, `journalctl`, ...), so
it always needs a real Linux environment underneath. On **Mac/Linux** that's a Multipass VM; on
**Windows** that's WSL (Windows Subsystem for Linux) — no separate hypervisor tool needed there,
since WSL ships with Windows itself.

---

## 1. Get your own OpenAI API key

Self-serve: platform.openai.com → API keys → Create new key.

## 2. Install prerequisites

**Mac/Linux** — git and Multipass:
```bash
# Mac
brew install git
brew install --cask multipass

# Linux
sudo apt update && sudo apt install git -y
sudo snap install multipass
```

**Windows** — WSL with Ubuntu (from PowerShell, as Administrator):
```powershell
wsl --install -d Ubuntu
```
Reboot if prompted, then open the "Ubuntu" app from the Start menu. **Do every remaining step
inside that Ubuntu/WSL terminal, not PowerShell or cmd** — git, python, and everything else below
runs there.

## 3. Clone the repo

```bash
git clone https://github.com/Vpruthvika/NODE-IQ.git
cd NODE-IQ
```

The repo is public, so no GitHub authentication is needed to clone it.

## 4. Launch and provision — one command

**Mac/Linux** — launches a fresh Multipass VM and provisions it:
```bash
multipass list                      # check this name isn't already taken
chmod +x deploy.sh
./deploy.sh nodeiq-v2
```

- First argument (optional): a VM name of your choice — **check `multipass list` first**. Reusing
  a name that's already taken fails with `launch failed: instance "..." already exists`. If that
  happens on a VM you don't need anymore: `multipass delete <name> && multipass purge`, then
  re-run with the same name, or just pick a different one.
- You'll then be prompted with `Enter OpenAI API Key:` — type/paste it and press Enter. Nothing is
  echoed to the screen, and unlike a CLI argument it never lands in shell history or shows up in
  `ps` output while the script runs.

This one command launches the VM, waits for it to be reachable, copies the OpenAI key onto it,
clones the repo, sets up the Python venv, installs dependencies, and creates the `nodeiq` launcher.

**Windows (WSL)** — no VM to launch here; you're already inside Linux, so this provisions the repo
you cloned in step 3 in place:
```bash
chmod +x setup-wsl.sh
./setup-wsl.sh
```

You'll be prompted for your OpenAI key the same way as above. This installs the system packages,
sets up the Python venv, installs dependencies, and creates the `nodeiq` launcher — all inside your
current WSL filesystem.

## 5. Run it

**Mac/Linux** — shell into the VM first:
```bash
multipass shell nodeiq-v2
nodeiq
```
**Don't skip `multipass shell`.** Running `nodeiq` directly in your Mac/Linux laptop's own
terminal will fail — the collectors shell out to Linux-only commands (`free`, `systemctl`, ...)
that don't exist outside the VM. You have to actually be inside it first.

**Windows (WSL)** — just run it; you never left Linux:
```bash
nodeiq
```

Type a question, e.g. `How much memory is available?`. Type `exit` to leave.

---

## If something goes wrong

See the **Troubleshooting** section in [README.md](README.md).
