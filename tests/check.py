"""Tests for reading data/subscribers.csv.

Written BEFORE the code they test (Test-Driven Generation).
`read_subscribers` does not exist yet, so these tests are expected to fail.
"""

from pathlib import Path

from mailroom.subscribers import read_subscribers

# tests/check.py -> parent is tests/ -> parent again is the project root
DATA_FILE = Path(__file__).parent.parent / "data" / "subscribers.csv"


def test_every_value_is_a_string() -> None:
    """Everything read from a CSV is text, even dates like '2026-10-14'."""
    rows = read_subscribers(DATA_FILE)
    for row in rows:
        for value in row.values():
            assert isinstance(value, str)


def test_total_number_of_rows_is_24() -> None:
    """The header line is not a subscriber, so it must not be counted."""
    rows = read_subscribers(DATA_FILE)
    assert len(rows) == 24


def test_sports_teams_group_has_8_rows() -> None:
    """Count only the rows whose group column is 'sports-teams'."""
    rows = read_subscribers(DATA_FILE)
    sports_rows = [row for row in rows if row["group"] == "sports-teams"]
    assert len(sports_rows) == 8
