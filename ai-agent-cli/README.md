# AI Agent CLI

A small Python prototype for asking an orchestrated CLI agent a question from
PowerShell.

## Flow

```text
User question
   -> CLI
   -> Orchestrator agent
   -> Chooses handler agent
   -> General agent answers using OpenAI API
   -> Prints response in terminal
```

Prototype 1 has one real handler: `general_agent`.

## Setup

```powershell
git init
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e . --group dev
```

Create a `.env` file:

```env
OPENAI_API_KEY=your_api_key_here
OPENAI_MODEL=gpt-5.5
```

## Run

```powershell
agent ask "Explain pytest fixtures simply"
```

## Test and lint

```powershell
pytest
ruff check .
ruff format .
```

