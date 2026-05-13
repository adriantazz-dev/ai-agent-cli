# Architecture

## Purpose

This document captures the AI agent CLI architecture, implementation decisions, and integration roadmap.
It is designed to be easy to update whenever new milestones appear or the framework changes.

## Status Tracking

The sections below also include task status tracking using the following values:
- `todo`
- `planning`
- `executiong`
- `validation`
- `deploy`

## Current Implementation

### Package layout
- `src/agent_cli/` - source package
- `src/agent_cli/main.py` - CLI entrypoint and Typer command definitions
- `src/agent_cli/config.py` - configuration loader using `.env` and `pydantic`
- `src/agent_cli/openai_client.py` - OpenAI client wrapper
- `src/agent_cli/agents/` - orchestrator and current handlers
- `tests/` - unit tests
- `pyproject.toml` - packaging and CLI entry point

### Current architecture
- The CLI command is exposed as `agent ask` through `pyproject.toml`
- `main.py` loads settings, creates an OpenAI client, and routes through an orchestrator
- `orchestrator.py` decides which handler should process the user's prompt
- `general_agent.py` is the first handler and calls OpenAI via `ask_model()`
- Responses are printed to the console using the CLI console helpers

## Configuration

Current runtime settings:
- `OPENAI_API_KEY`
- `OPENAI_MODEL` (defaults to `gpt-5.4-mini`)

Future integration settings should follow the same environment-driven pattern:
- Gmail settings: `GMAIL_CLIENT_ID`, `GMAIL_CLIENT_SECRET`, `GMAIL_REFRESH_TOKEN`, `GMAIL_USER`
- WhatsApp settings: `WHATSAPP_API_KEY`, `WHATSAPP_SENDER`, `WHATSAPP_PROVIDER`

## Extension model

### Goal
Enable external integrations without changing the core CLI flow.

### Proposed structure
- `src/agent_cli/agents/` - handler interfaces and routing logic
- `src/agent_cli/integrations/` - provider connectors for external services
- Each integration should expose a small, consistent adapter API
- The orchestrator should route requests to handlers or connectors based on intent or explicit command

### Principles
- Keep core CLI and orchestration independent of service-specific logic
- Encapsulate provider-specific auth, API calls, and error handling inside connector modules
- Use a common request/response interface for handlers
- Document all new integration flows in this file when added

## Planned POC integrations

### Gmail POC
- Implement a Gmail connector for send-only email capability
- Provide a CLI command/subcommand for email actions
- Load Gmail config securely through the environment

### WhatsApp POC
- Use a provider connector for WhatsApp messaging
- Recommended first provider: Twilio WhatsApp for a fast POC
- Add a CLI command/subcommand for send-message actions

## Milestones and status

| Milestone | Subtask | Status | Notes |
|---|---|---|---|
| Core framework | Document current architecture | validation | Created `ARCHITECTURE.md` |
| Core framework | Define handler/connector abstractions | planning | Orchestrator currently returns general agent only |
| Core framework | Add integration registry | todo | Needed for Gmail/WhatsApp routing |
| Gmail integration | Design Gmail connector and config | todo | Gmail POC scoped to send-only first |
| Gmail integration | Implement Gmail connector module | todo | |
| Gmail integration | Add CLI subcommand for email | todo | |
| WhatsApp integration | Select provider and auth method | planning | Twilio recommended |
| WhatsApp integration | Implement WhatsApp connector module | todo | |
| WhatsApp integration | Add CLI subcommand for WhatsApp | todo | |
| Testing | Add unit tests for routing and config | todo | |
| Documentation | Update README with examples | todo | |

## Update process

Whenever a feature is added or architectural structure changes:
1. Add or update the relevant milestone entry in this document.
2. Add a short note under `Notes` describing the change.
3. Keep status values aligned with the workflow:
   - `todo`
   - `planning`
   - `executiong`
   - `validation`
   - `deploy`

## Decision log

- Keep the `src/` package layout and Typer-based CLI entry point
- Use a pluggable handler and connector architecture
- Keep OpenAI as the general fallback conversational engine
- Treat Gmail and WhatsApp as separate integration modules
- Maintain a single repository-level architecture document for visibility
