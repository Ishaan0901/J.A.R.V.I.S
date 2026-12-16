# JARVIS

**Just A Rather Very Intelligent System**: a local-first, cloud-LLM-powered multi-agent desktop assistant.

> **Status: work in progress.** This README describes the basic idea and the current state of the project. Things will change as development continues.

## Overview

JARVIS understands a request, picks the right specialist agent, runs approved tools, and returns the result. The Python app and all tools run on the laptop. Language model inference is done through the Groq API, so no local model is required.

```
User request -> Streamlit UI -> Supervisor -> one specialist agent -> tools / SQLite -> answer
```

The Supervisor chooses only the agent that is needed. Agents are not all run for every request.

## Tech stack

| Component | Technology |
|-----------|------------|
| Language | Python |
| LLM inference | Groq API (free tier only) |
| Agent orchestration | LangGraph |
| LLM / tool integration | LangChain |
| Interface | Streamlit |
| Storage | SQLite |
| System monitoring | psutil, platform |
| File operations | pathlib (limited to approved folders) |

## Agents

| # | Agent | File | Purpose | Tools file | Status |
|---|-------|------|---------|------------|--------|
| 1 | System | `system_agent.py` | CPU, RAM, disk and OS info | `system_tools.py` | Done |
| 2 | File | `file_agent.py` | List and search files in approved folders. Organizing files and reading PDFs are planned | `file_tools.py` | In progress |
| 3 | Research | `research_agent.py` | Web search, read pages, summarize with source links | `web_tools.py` | Planned |
| 4 | Coding | `coding_agent.py` | Write and explain code, fix errors, run approved scripts in a restricted workspace | `coding_tools.py` | Planned |
| 5 | Productivity | `productivity_agent.py` | Notes, tasks and reminders | `notes_tools.py`, `reminder_tools.py` | Planned |
| 6 | Communication | `communication_agent.py` | Draft emails and messages, improve grammar, summarize text | No tools, LLM only | Done |
| - | Supervisor | `supervisor_agent.py` | Reads the request and picks one agent | No tools | Done (routes to System, File, Communication) |

## Current features

- Streamlit chat UI with conversation history saved in SQLite
- Supervisor routing to the System, File and Communication agents
- File tools restricted to approved folders (`workspace/documents`, `workspace/generated_code`, `workspace/outputs`)

## Safety principles

- The Groq API key lives in `.env` and is never committed.
- File tools only work inside approved folders.
- Web pages and retrieved files are treated as untrusted content, not instructions.
- Sensitive actions (delete, overwrite, send, risky commands) will require explicit user approval.
- Generated code will run only in a restricted workspace with timeouts.

## Getting started

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

Create a `.env` file in the project root:

```
GROQ_API_KEY=your_key_here
```

Run the app:

```bash
streamlit run app.py
```

## Out of scope for version 1

- Local LLMs (such as Ollama) and paid model APIs
- Voice input and output, and the HUD-style interface
- Automatic sending of emails or other external account actions
- Unrestricted shell access

## Limitations

- Groq free-tier quotas and available models can change.
- The Supervisor currently picks a single agent per request, so multi-step requests are not handled yet.
- The project is under active development and has not been fully tested.