# Mailroom

Mailroom is a command-line tool for one newsletter: [Epatchy.com](https://epatchy.com).
It reads the subscribers, checks an issue, and sends it to a practice mail
server.

It is also a Python project built step by step as a hands-on way to learn
programming fundamentals and professional software engineering practices.

> **Status:** early development. Mailroom can read a subscriber CSV file and
> print a count report. Checking an issue has started: a tested function
> (`check_issue` in `src/mailroom/issue.py`) reports an empty or
> whitespace-only subject or body, but no command uses it yet. Two date
> commands work: `subscribers --since-days N` lists who joined recently, and
> `next-send` prints the next send date. Sending is not built yet.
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

### Recent subscribers

List who joined in the last N days. The cutoff day (run date minus N days)
counts. Use `--file` to read a different CSV (it needs `first_name`,
`last_name` and `joined_on` columns):

```powershell
uv run python -m mailroom subscribers --since-days 30 --run-date 2026-11-20
```

```
2026-10-22 Dana Whitfield
2026-10-23 Isaac Delgado
2026-10-24 Luis Ferreira
2026-10-26 Walter Dunbar
2026-10-27 Tamara Voss
2026-10-28 Alicia Brandt
Total: 6
```

### Next send date

An issue goes out on the first Monday of the month after the run date:

```powershell
uv run python -m mailroom next-send --run-date 2026-11-20
```

```
2026-12-07
```

`--run-date` is optional on both commands. Without it, Mailroom uses today's
date in UTC. Dates are written as `YYYY-MM-DD`.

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
tests/          automated tests (test_check.py, test_dates.py)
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
