# Predictions log

A record of my guesses before running code (the **P** in PRIMM-AI+).
The gap between my prediction and the real result is where I learn.

How to use: write the prediction *before* running anything, then fill in the
result and what I learned.

## Template

### YYYY-MM-DD: short title
- **Code / command:**
- **My prediction:**
- **Actual result:**
- **Match?** yes / no
- **What I learned:**

---

## 1. First run of Mailroom
- **Code / command:** `uv run mailroom` (starter `main()` that calls `print`)
- **My prediction:** It prints `Hello from mailroom!` because the code uses
  Python's `print` function.
- **Actual result:** `Hello from mailroom!`. The first run worked, a later run
  was blocked by Windows Application Control (the `.exe` launcher), and
  `uv run python -m mailroom` printed the same text.
- **Match?** yes
- **What I learned:** `print` produces the text, but the line
  `mailroom = "mailroom:main"` in `pyproject.toml` is what connects the command
  name to the `main` function.

## 2. Modify step (pending)
- **Code / command:** change `main()` to `print("Hi")`, then run
  `uv run python -m mailroom`
- **My prediction:** _(write it here before running)_
- **Actual result:**
- **Match?**
- **What I learned:**
