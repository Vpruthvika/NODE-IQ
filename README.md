# NodeIQ

NodeIQ is an AI-powered Linux system health analyzer. You ask it a question in plain English
("how much memory is free?", "is my firewall on?"), and it decides which real Linux diagnostic
command(s) it actually needs, runs only those, and answers using nothing but that live output.

Runs on **Ubuntu only** — many collector commands (`free`, `systemctl`, `journalctl`, `ss`,
`ufw`) don't exist on macOS/Windows directly. On **Mac/Linux** that Ubuntu box is a Multipass VM;
on **Windows** it's WSL (Windows Subsystem for Linux) — no extra hypervisor tool needed there.

---

## How it actually works

```
 you type a question
        │
        ▼
 main.py  ──loads .env, builds OpenAI client──►  nodeiq_agent.run_chat_loop()
        │
        ▼
 nodeiq_agent.ask_nodeiq(client, question)
        │
        ├─► Call 1 to OpenAI: "here's the question + a menu of 27 tools, pick what you need"
        ├─► model returns zero or more function_call items
        ├─► only the requested tool(s) run, concurrently (ThreadPoolExecutor) — everything
        │      else in the registry stays completely idle
        ├─► results written to report.json (only this question's data, overwritten each time)
        ├─► Call 2 to OpenAI: "here's what the tools returned, answer now"
        ▼
 answer rendered as Markdown in the terminal (rich)
```

Two things make this an **agent**, not just an API wrapper:
1. The model — not the code — decides which Linux commands are relevant to a question.
2. The code executes those commands and hands the raw output back for a second pass.

**Why two OpenAI calls instead of one:** the model can't decide what data it needs *and*
synthesize an answer from that data in the same pass — the data doesn't exist yet when the
first call is made. It has to say what it needs, the code fetches it, then the model sees the
real result before answering.

**Why `ThreadPoolExecutor` and not `asyncio`/`multiprocessing`:** each tool call spends its time
waiting on a subprocess (I/O-bound), not computing. Threads release the GIL while blocked on
I/O, so multiple subprocess waits overlap without the overhead of separate processes or a bigger
async rewrite (`subprocess.run` is blocking).

**Why this replaced the original design:** the project used to run all ~27 diagnostic commands
on every startup regardless of the question, then stuffed the entire dump into one prompt. That
traded a simple mental model for real waste — cost, `sudo` prompts, and unnecessary command
execution on every single question. Moving to on-demand tool-calling means 0–N commands run,
only ever the ones a given question needs.

---

## Project structure

```
NodeIQ/
├── main.py                 # entry point: load .env, build OpenAI client, hand off to the loop
├── nodeiq_agent.py          # orchestration: tool schemas, the 2-call OpenAI flow, chat loop
├── collectors/
│   ├── base.py              # the one subprocess wrapper everything else is built on
│   ├── memory_cpu.py, disk.py, services.py, logs.py,
│   │   network.py, cron.py, permissions.py   # command wrappers, grouped by category
│   └── __init__.py          # TOOL_REGISTRY — name → {function, description}, single source
│                             # of truth for both what the model is told exists and what runs
├── deploy.sh                 # Mac/Linux: launches + fully provisions a Multipass VM
├── setup-wsl.sh               # Windows (WSL): provisions NodeIQ in place, no VM needed
├── requirements.txt
├── .gitignore
└── report.json               # generated — only the most recent question's tool output
```

---

## Tech stack

Python · OpenAI API (function-calling) · `python-dotenv` · `rich` (Markdown-rendered terminal
output) · Ubuntu Linux · Multipass (Mac/Linux) · WSL (Windows)

---

## Getting started

Full from-scratch walkthrough (installing prerequisites, cloning, running `deploy.sh`, launching
the Multipass VM) lives in [Documentation/SETUP.md](Documentation/SETUP.md).

---

## Example questions

Should answer:
```
Current system status          How much memory is available?
What is my disk usage?         How many failed services are running?
Is my firewall enabled?        Show my recent logs.
What are the open ports?       Which process is using the most CPU?
```

Should refuse (no tool provides this data — the system prompt forbids guessing):
```
What happened yesterday?              Who logged into the server last week?
Which Python packages are installed?  What software did I install today?
```

---

## Security considerations

- **No command injection surface** — every collector calls `subprocess.run([...])` with a fixed
  argument list, never a shell string built from user input. The question only ever selects
  *which* pre-written function runs, never *what arguments* get passed to a shell.
- **Secrets never touch source code** — `OPENAI_API_KEY` lives in `.env` (gitignored), loaded via
  `load_dotenv()` at runtime.
- **`stdin=subprocess.DEVNULL`** on every collector call — without this, a `sudo`-prefixed
  command (`get_firewall`, `get_open_ports_with_process`) would hang indefinitely trying to
  prompt for a password on a stream nobody can answer. A `timeout=10` backstops this further.
- **Least-privilege visibility** — the model only ever sees output from the 27 registered
  functions; it can't browse the filesystem or run arbitrary commands.

---

## Known limitations

- No conversation memory across questions — each question starts a fresh exchange with the model
- Two full OpenAI round-trips per question (latency/cost trade-off for grounded answers)
- No caching — asking the same question twice re-runs the command and re-calls OpenAI both times
- Single-user, single-machine tool — no auth beyond the OpenAI key
- `report.json` reflects only the last question asked, not a full system snapshot

---

## Future improvements

Result caching · a cheaper/faster model for the "decide" call · parameterized tools (e.g.
`get_error_logs(lines=100)`) · structured logging · multi-turn conversation support · Docker
support · Prometheus/Grafana integration for continuous monitoring instead of on-demand snapshots.

---

## Author

**V. Pruthvika** — DevOps Internship Project
