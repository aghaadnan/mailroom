# Owner predictions log

My own predictions, written *before* running the code.
Rule: write the guess first, then run, then fill in the result.

## 2026-12-03: Reading `data/subscribers.csv` with `csv.DictReader`

**Code to be run:**

```python
import csv

with open("data/subscribers.csv", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    rows = list(reader)

print(len(rows))
print(rows[0])
```

**My prediction:**
1. `print(len(rows))` will show 24 rows.
2. `print(rows[0])` will print Marcus and his other columns, and the type is string.

**Actual result:**

```
24
{'first_name': 'Marcus', 'last_name': 'Reyes', 'email': 'marcus.reyes@example.com', 'group': 'sports-teams', 'joined_on': '2026-10-14', 'consent': 'practice list'}
<class 'dict'>
```

**Match?** Partly. 24 rows was right, and Marcus with all his columns was right.
The type was wrong: `rows[0]` is a `dict`, not a string.

**What I learned:**
- The header line is not counted as a row. `DictReader` uses it for the keys.
- Each row is a `dict`, and the values inside it are strings. Even
  `'2026-10-14'` is text, not a date.
- Because rows are read by column name, `row["email"]` still works if the
  columns are reordered in the CSV.

## 2026-12-03: First run of `tests/check.py` (before any implementation)

**Command run:** `uv run pytest tests/check.py`

**My prediction:** The tests will fail, because `read_subscribers` doesn't
exist yet.

**Actual result:**

```
collected 0 items / 1 error
ERROR collecting tests/check.py
tests\check.py:9: in <module>
    from mailroom.subscribers import read_subscribers
E   ModuleNotFoundError: No module named 'mailroom.subscribers'
1 error in 0.48s
```

**Match?** Mostly. The reason was right: the code we need doesn't exist yet.
But the three tests did not "fail". None of them ran at all (0 items
collected), because the import on line 9 broke while pytest was loading the
file.

**What I learned:**
- "Error" and "failed" are different in pytest. An error during collection
  means the test file could not even be loaded. A failure means the test ran
  and an `assert` was false.
- The missing piece is the module `mailroom.subscribers`, not only the
  function, so Python stopped at the import.

## 2026-12-03: `tests/check.py` after adding `read_subscribers`

**Command run:** `uv run pytest tests/check.py`

**My prediction:** All three tests will pass, because the function will read
the CSV correctly.

**Actual result:** `3 passed in 0.10s`. Ruff check and format passed, and
pyright reported 0 errors.

**Match?** Yes.

**What I learned:**
- The three tests passed because they describe exactly what `read_subscribers`
  should do: all values are strings, there are 24 rows, and 8 of them are
  `sports-teams`.
- Writing the tests first meant we knew what "correct" looked like before
  writing any code.
