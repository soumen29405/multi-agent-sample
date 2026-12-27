# Multi-Agent Sample

A Python sequential multi-agent prototype using the OpenAI Responses API.

## Architecture

Task → Researcher → Analyst → Reviewer → Final answer

Each stage receives the accumulated outputs of previous stages. Agents are logical roles, not separate processes. The researcher has no web access; its output is preliminary reasoning, not verified research.

## Setup

Python 3.10+ recommended.

```bash
python -m venv .venv
python -m pip install -r requirements.txt
```

Set `OPENAI_API_KEY` in your environment (PowerShell):

```powershell
$env:OPENAI_API_KEY="your-key"
```

Optional: set `OPENAI_MODEL` to a model available to your account.

```bash
python multi_agent.py "Explain zero trust for AI agents"
python -m unittest discover -s tests
```

The program makes three sequential API calls and prints JSON with the outputs of each role. API usage may incur charges. Do not submit confidential data without appropriate authorization. There is no external tool access, memory, persistence, citation verification, parallelism, or production security layer.

## Testing

Offline tests use a mock client; live API behavior is not verified. MIT license.
