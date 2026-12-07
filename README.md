# Mailroom

Mailroom is a command-line tool for one newsletter: [Epatchy.com](https://epatchy.com).
It reads the subscribers, checks an issue, and sends it to a practice mail
server.

It is also a Python project built step by step as a hands-on way to learn
programming fundamentals and professional software engineering practices.

> **Status:** early development. Mailroom can read a subscriber CSV file and
> print a count report. Checking an issue has started: a tested function
> (`check_issue` in `src/mailroom/issue.py`) reports an empty or
> whitespace-only subject or body, but no command uses it yet. A tested
> function (`joined_in_last_30_days` in `src/mailroom/subscribers.py`) finds
> subscribers who joined on or after the run date minus 30 days, but no
> command uses it yet. Sending is not built yet.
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

Print the subscriber count report for the practice list
(`data/subscribers.csv`):

```powershell
uv run python -m mailroom
```

Example output:

```
Total: 24
sports-teams: 8
first-responders: 8
brands-local-business: 8
```

To count a different CSV file, pass its path. The file needs a `group` column:

```powershell
uv run python -m mailroom path\to\other.csv
```

## Development

| Task | Command |
|---|---|
| Run tests | `uv run pytest tests/check.py` |
| Check style and likely bugs | `uv run ruff check` |
| Format code | `uv run ruff format` |
| Check types | `uv run pyright` |

## Project layout

```
src/mailroom/   the application code
tests/          automated tests (check.py)
data/           fake practice subscriber list (not real people)
notes/          prediction logs for the PRIMM-AI+ practice
pyproject.toml  project metadata and tool settings
AGENTS.md       persistent rules for AI agents working on this project
CLAUDE.md       imports AGENTS.md for Claude Code
```

## Learning approach

This project follows the PRIMM-AI+ method (Predict, Run, Investigate, Modify,
Make) from the Agent Factory programming-fundamentals course. The full rules
live in [AGENTS.md](AGENTS.md).
