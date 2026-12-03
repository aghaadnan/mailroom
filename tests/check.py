"""Tests for reading data/subscribers.csv.

Written BEFORE the code they test (Test-Driven Generation).
`read_subscribers` does not exist yet, so these tests are expected to fail.
"""

from pathlib import Path

import pytest

from mailroom import main
from mailroom.subscribers import count_by_group, format_report, read_subscribers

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


def test_count_by_group_counts_each_group() -> None:
    """Small made-up rows: two in 'a', one in 'b'."""
    rows = [{"group": "a"}, {"group": "b"}, {"group": "a"}]
    assert count_by_group(rows) == {"a": 2, "b": 1}


def test_count_by_group_on_empty_list_is_empty() -> None:
    """No subscribers means no groups, and it must not crash."""
    assert count_by_group([]) == {}


def test_count_by_group_on_real_file() -> None:
    """The practice list has three groups with 8 subscribers each."""
    rows = read_subscribers(DATA_FILE)
    assert count_by_group(rows) == {
        "sports-teams": 8,
        "first-responders": 8,
        "brands-local-business": 8,
    }


def test_format_report_shows_total_then_each_group() -> None:
    """Total first, then one 'group: count' line per group, in first-seen order."""
    rows = [{"group": "a"}, {"group": "b"}, {"group": "a"}]
    assert format_report(rows) == "Total: 3\na: 2\nb: 1"


def test_format_report_with_no_rows_shows_zero_total() -> None:
    """An empty list still gives a sensible report instead of crashing."""
    assert format_report([]) == "Total: 0"


def test_main_prints_the_report_for_the_given_file(
    capsys: pytest.CaptureFixture[str],
) -> None:
    """Running main with a path prints the report. capsys captures the print."""
    main([str(DATA_FILE)])
    printed = capsys.readouterr().out
    assert "Total: 24" in printed
    assert "sports-teams: 8" in printed
