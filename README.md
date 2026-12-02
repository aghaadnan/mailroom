# Mailroom

Mailroom is a command-line tool for one newsletter: [Epatchy.com](https://epatchy.com).
It reads the subscribers, checks an issue, and sends it to a practice mail
server.

It is also a Python project built step by step as a hands-on way to learn
programming fundamentals and professional software engineering practices.

> **Status:** early setup. The program currently only prints a greeting.
> The features above are the goal; this README will be updated as each one is
> built.

## Requirements

- [UV](https://docs.astral.sh/uv/) (it installs the right Python for you)
- Python 3.15 (managed by UV)

## Setup

```powershell
git clone https://github.com/aghaadnan/mailroom.git
cd mailroom
uv sync
```

`uv sync` creates a private environment (`.venv`) and installs everything
listed in `pyproject.toml` / `uv.lock`.

## Usage

```powershell
uv run python -m mailroom
```

## Development

| Task | Command |
|---|---|
| Run tests | `uv run pytest` |
| Check style and likely bugs | `uv run ruff check` |
| Format code | `uv run ruff format` |
| Check types | `uv run pyright` |

## Project layout

```
src/mailroom/   the application code
tests/          automated tests
pyproject.toml  project metadata and tool settings
AGENT.md        persistent rules for AI agents working on this project
CLAUDE.md       imports AGENT.md for Claude Code
```

## Learning approach

This project follows the PRIMM-AI+ method (Predict, Run, Investigate, Modify,
Make) from the Agent Factory programming-fundamentals course. The full rules
live in [AGENT.md](AGENT.md).
