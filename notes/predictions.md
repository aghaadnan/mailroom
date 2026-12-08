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

## 2026-12-03: `tests/check.py` with `count_by_group` tests, before implementation

**Command run:** `uv run pytest tests/check.py`

**My prediction:** The tests will fail because `count_by_group` doesn't exist
yet. The error will say the function is not defined.

**Actual result:**

```
collected 0 items / 1 error
ERROR collecting tests/check.py
E   ImportError: cannot import name 'count_by_group' from 'mailroom.subscribers'
1 error in 0.32s
```

**Match?** Mostly. The reason was right: `count_by_group` doesn't exist yet.
But the message is an `ImportError` ("cannot import name"), not "not defined",
and again no test ran, because the import on line 9 broke while loading.

**What I learned:**
- "Not defined" (`NameError`) happens when code uses a name that was never
  created. `ImportError` happens one step earlier, when we ask another module
  for a name it does not have.
- All 6 tests, including the 3 old ones that were passing, are blocked until
  the import works. One missing name in the import line stops the whole file.

## 2026-12-03: `tests/check.py` after adding `count_by_group`

**Command run:** `uv run pytest tests/check.py`

**My prediction:** All 6 tests will pass, because the function will count
correctly.

**Actual result:** `6 passed in 0.08s`. Ruff check and format passed, and
pyright reported 0 errors.

**Match?** Yes.

**What I learned:**
- Once the missing function existed, the import worked and all 6 tests ran
  and passed, including the 3 old ones.
- `counts.get(group, 0) + 1` is how the function counts: look up the current
  count, using 0 if the group has not been seen yet, then add one.

## 2026-12-03: `tests/check.py` with report and `main` tests, before implementation

**Command run:** `uv run pytest tests/check.py`

**My prediction:** They will all fail because `format_report` doesn't exist yet.

**Actual result:**

```
collected 0 items / 1 error
ERROR collecting tests/check.py
E   ImportError: cannot import name 'format_report' from 'mailroom.subscribers'
1 error in 0.31s
```

**Match?** Mostly. The reason was right: `format_report` doesn't exist yet. But
the tests did not "fail". None of them ran (0 collected), because the import
on line 12 broke while pytest was loading the file. Same pattern as the last
two times.

**What I learned:**
- With a missing name in the import line, nothing runs, so we see an
  `ImportError` and not 9 separate failures.
- `main` exists but takes no argument yet, so `main([path])` would also break.
  We cannot see that yet, because Python stops at the first problem.

## 2026-12-03: `tests/check.py` after adding `format_report` and `main(argv)`

**Command run:** `uv run pytest tests/check.py`

**My prediction:** All 9 will pass because the functions will work correctly.

**Actual result:** `9 passed in 0.15s`. Ruff check and format passed, and
pyright reported 0 errors. `uv run python -m mailroom` printed:

```
Total: 24
sports-teams: 8
first-responders: 8
brands-local-business: 8
```

**Match?** Yes.

**What I learned:**
- Once both missing pieces existed (`format_report` and `main(argv)`), all 9
  tests passed, and the real command agrees with the shell count we did by hand.
- `format_report` builds text and `main` prints it. Keeping them apart is what
  made the text easy to test.

## 2026-12-07: `tests/check.py` with `check_issue` tests, before implementation

**Command run:** `uv run pytest tests/check.py`

**My prediction:** The 9 old tests will pass and the 5 new tests will fail.

**Actual result:**

```
ERROR collecting tests/check.py
tests\check.py:12: in <module>
    from mailroom.issue import check_issue
E   ModuleNotFoundError: No module named 'mailroom.issue'
1 error in 0.48s
```

**Match?** No. No test ran at all: not the 9 old ones, not the 5 new ones.

**What I learned:**
- All the tests live in one file, and the imports at the top of that file run
  before any test. If one import breaks, the whole file fails to load, so the
  old tests are blocked too, even though their code is fine.
- This time it is `ModuleNotFoundError` (the whole file `mailroom/issue.py` is
  missing), not `ImportError` (a file that exists but lacks a name).

## 2026-12-07: `tests/check.py` after adding `check_issue` in `issue.py`

**Command run:** `uv run pytest tests/check.py`

**My prediction:** 9 will pass and the 5 new tests will fail.

**Actual result:** `14 passed in 0.21s`. Ruff check and format passed (the
import-order warning disappeared once `issue.py` existed), and pyright
reported 0 errors.

**Match?** Partly. The 9 old tests passed as predicted, but the 5 new tests
passed too.

**What I learned:**
- Once `issue.py` existed, the import worked, so every test could run. The new
  tests only fail if `check_issue` gives a wrong answer, and it gave the right
  one for all 5 cases.
- `subject.strip()` removes spaces from both ends. `"   ".strip()` gives `""`,
  and `not ""` is `True`, so whitespace-only text counts as empty.

## 2026-12-07: Modify step: second `if` changed to `elif` in `check_issue`

**Command run:** `uv run pytest tests/check.py`

**My prediction:** Only `test_both_empty_gives_both_problems` will fail.

**Actual result:**

```
E       AssertionError: assert ['Subject is empty'] == ['Subject is ...ody is empty']
FAILED tests/check.py::test_both_empty_gives_both_problems
1 failed, 13 passed in 0.51s
```

After changing `elif` back to `if`: 14 passed.

**Match?** Yes. (My first guess, before thinking it through, was three tests.
That was wrong.)

**What I learned:**
- `elif` only runs when the `if` above it was false. With `elif`, an empty
  subject means the body is never checked.
- It only matters when the subject is empty AND the body is empty, so only one
  test catches it. That test exists because we asked for "report every
  problem at once".
- This is the first real *failure* (an `assert` that was false) instead of an
  import *error*. pytest shows what it got and what it expected.

## 2026-12-07: Boundary test for "joined in the last 30 days"

**Decision:** run date 20 November 2026. Someone who joined exactly 30 days
earlier (21 October) counts. Rule: `joined_on >= run_date - 30 days`.

**Test rows:** A joined 20 October, B joined 21 October, C joined 22 October.

**Prediction 1 (which test rows are in the last 30 days?):** B and C.

**Prediction 2 (what will `uv run pytest` show before the code exists?):**
pytest will give import error.

**Extra prediction (real `data/subscribers.csv`, run date 20 November 2026):**
Alicia Tamara and Walter from last 30 days.

**Command run:** `uv run pytest tests/check.py` (test written, code not yet)

**Actual result (prediction 2):**

```
E   ImportError: cannot import name 'joined_in_last_30_days' from 'mailroom.subscribers'
1 error in 0.33s
```

**Match? (prediction 2)** Yes. It is `ImportError` (the file `subscribers.py`
exists but the name is missing), not `ModuleNotFoundError`. No test ran, not
even the 14 old ones, because the import at the top of the file failed.

**After writing `joined_in_last_30_days`:** `15 passed in 0.14s`. Ruff
check and format passed, pyright reported 0 errors.

**Match? (prediction 1)** Yes. The test expects B and C, and it passes.

**Actual result (extra prediction, real file, run date 20 November 2026):**

```
2026-10-22 Dana Whitfield
2026-10-23 Isaac Delgado
2026-10-24 Luis Ferreira
2026-10-26 Walter Dunbar
2026-10-27 Tamara Voss
2026-10-28 Alicia Brandt
Total: 6
```

**Match? (extra prediction)** Partly. Alicia, Tamara and Walter are in, but
so are Dana, Isaac and Luis. The prediction found 3 of the 6.

**What I learned:** (for me to fill in)

## 2026-12-07: Leap year: cutoff day for run date 1 March

**Understanding check (2028, leap year):** I said the cutoff for run date
1 March 2028 is 31 Jan 2028. Checked with Python:
`date(2028, 3, 1) - timedelta(days=30)` gives `2028-01-31`. **Match.**

**My prediction (2027, not a leap year):** 30 Jan 2027

**Command run:** `uv run pytest tests/check.py`, with a new test
`test_joined_in_last_30_days_handles_leap_year`. The test was written from my
predicted cutoffs: a row on the cutoff is in, a row the day before is out.

**Actual result:** `16 passed in 0.10s`. Ruff check and format passed,
pyright reported 0 errors.

**Match?** Yes. 30 Jan 2027 is in and 29 Jan 2027 is out, so the cutoff is
30 Jan 2027.

**What I learned:** (for me to fill in)

## 2026-12-08: How many characters `check_subject` counts

**Question:** If the first line is `Subject:    Hello   ` (spaces before and
after), how many characters does `check_subject` count?

**My prediction:** 20 characters

**Command run:**
`uv run python -c "print(len('Subject:    Hello   '), len('Subject:    Hello   '.removeprefix('Subject:').strip()))"`

**Actual result:** `20 5`. The whole line is 20 characters, but
`check_subject` counts 5.

**Match?** No. I counted the whole line. The code first cuts off
`Subject:` with `removeprefix`, which leaves `"    Hello   "`, then removes
the spaces at both ends with `.strip()`, which leaves `"Hello"`. So it counts
5. This is the same `.strip()` that makes a subject of only spaces count as
empty.

**What I learned:** (for me to fill in)
