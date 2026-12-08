"""Tests for the subscriber report, the issue check, and recent subscribers.

Written BEFORE the code they test (Test-Driven Generation): each test was
seen to fail first, and the code was written afterwards to make it pass.
"""

from datetime import date
from pathlib import Path

import pytest

from mailroom import main
from mailroom.issue import check_issue
from mailroom.subscribers import (
    count_by_group,
    format_report,
    joined_in_last_days,
    read_subscribers,
)

# tests/test_check.py -> parent is tests/ -> parent again is the project root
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


def test_valid_issue_has_no_problems() -> None:
    """A subject and body with real text give an empty list of problems."""
    assert check_issue("October news", "Welcome to the newsletter.") == []


def test_empty_subject_is_a_problem() -> None:
    assert check_issue("", "Welcome to the newsletter.") == ["Subject is empty"]


def test_empty_body_is_a_problem() -> None:
    assert check_issue("October news", "") == ["Body is empty"]


def test_both_empty_gives_both_problems() -> None:
    """Report every problem at once, subject first."""
    assert check_issue("", "") == ["Subject is empty", "Body is empty"]


def test_whitespace_only_subject_counts_as_empty() -> None:
    """Only spaces looks empty to a reader, so it counts as empty."""
    assert check_issue("   ", "Welcome to the newsletter.") == ["Subject is empty"]


def test_joined_in_last_days_includes_the_cutoff_day() -> None:
    """Run date 20 Nov 2026. 30 days back is 21 Oct, and that day counts.

    A (20 Oct) is one day too early. B (21 Oct) is exactly on the cutoff.
    C (22 Oct) is one day inside.
    """
    rows = [
        {"first_name": "A", "joined_on": "2026-10-20"},
        {"first_name": "B", "joined_on": "2026-10-21"},
        {"first_name": "C", "joined_on": "2026-10-22"},
    ]
    recent = joined_in_last_days(rows, date(2026, 11, 20), days=30)
    assert [row["first_name"] for row in recent] == ["B", "C"]


def test_joined_in_last_days_handles_leap_year() -> None:
    """Same run date (1 March), different cutoff, because of February's length.

    2027: February has 28 days, so the cutoff is 30 Jan 2027.
    2028: February has 29 days, so the cutoff is 31 Jan 2028.
    Each year has one row on the cutoff (in) and one the day before (out).
    """
    rows = [
        {"first_name": "Out2027", "joined_on": "2027-01-29"},
        {"first_name": "In2027", "joined_on": "2027-01-30"},
        {"first_name": "Out2028", "joined_on": "2028-01-30"},
        {"first_name": "In2028", "joined_on": "2028-01-31"},
    ]
    recent_2027 = joined_in_last_days(rows[:2], date(2027, 3, 1), days=30)
    recent_2028 = joined_in_last_days(rows[2:], date(2028, 3, 1), days=30)
    assert [row["first_name"] for row in recent_2027] == ["In2027"]
    assert [row["first_name"] for row in recent_2028] == ["In2028"]
