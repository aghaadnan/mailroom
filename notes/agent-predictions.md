# Agent predictions log

The agent's own predictions, written *before* running a command or test.
The owner's predictions live in [predictions.md](predictions.md); this file is
only for the agent.

Why keep it: the agent is not always right either. Writing the guess down first
shows where the agent's mental model was wrong, and it shows the owner that
"nothing is accepted on faith" applies to the agent too.

Rules for this log:
- Write the prediction first, then run, then fill in the result.
- Only log predictions that were actually stated before the run. Never add one
  afterwards to look right.

## Template

### YYYY-MM-DD: short title
- **Command / change:**
- **Agent's prediction:**
- **Actual result:**
- **Match?** yes / no
- **What it shows:**

---

## 1. pytest with no tests yet
- **Command / change:** `uv run python -m pytest` in an empty project (no
  `tests/` folder)
- **Agent's prediction:** "no tests ran", because no tests exist yet.
- **Actual result:** `collected 0 items`, plus a warning that `testpaths`
  points at a folder (`tests/`) that does not exist.
- **Match?** Mostly. The core guess was right, but the warning about the
  missing `tests/` folder was unexpected.
- **What it shows:** a setting in `pyproject.toml` (`testpaths`) can point at
  something that does not exist yet. It is harmless, and it goes away as soon
  as we add the first test.

## 3. Modify step: print("Hi")
- **Command / change:** change `main()` in `src/mailroom/__init__.py` to
  `print("Hi")`, then run `uv run python -m mailroom`
- **Agent's prediction:** it prints `Hi`, and `__main__.py` needs no change,
  because it only calls `main()` and never contains the text.
- **Actual result:** `Hi`. `__main__.py` was not touched.
- **Match?** yes
- **What it shows:** `__main__.py` only starts the program. The text lives in
  `main()`, so changing one line in one place changed the output.

## 2. Reading the CSV (pending)
- **Command / change:** read `data/subscribers.csv` with Python's `csv` module
- **Agent's prediction:** _(to be written before the code is run)_
- **Actual result:**
- **Match?**
- **What it shows:**
