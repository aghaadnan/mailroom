"""Tests for the date features: recent subscribers and the next send date.

Written BEFORE the code they test (Test-Driven Generation).
The run date is always passed in, so these tests give the same answer on
any day they are run.
"""

from datetime import date
from pathlib import Path

import pytest

from mailroom import main
from mailroom.schedule import next_send_date
from mailroom.subscribers import joined_in_last_days, read_subscribers

DATA_FILE = Path(__file__).parent.parent / "data" / "subscribers.csv"


# --- Recent subscribers -------------------------------------------------------


def test_six_subscribers_joined_in_the_30_days_before_20_november() -> None:
    """Owner's spec: run date 2026-11-20, 30 days, real practice file -> 6."""
    rows = read_subscribers(DATA_FILE)
    recent = joined_in_last_days(rows, date(2026, 11, 20), days=30)
    assert len(recent) == 6


def test_joined_on_21_october_counts_for_run_date_20_november() -> None:
    """Owner's spec: 2026-10-21 is exactly 30 days back, and it counts."""
    rows = [{"first_name": "Edge", "joined_on": "2026-10-21"}]
    recent = joined_in_last_days(rows, date(2026, 11, 20), days=30)
    assert [row["first_name"] for row in recent] == ["Edge"]


def test_since_days_changes_the_cutoff() -> None:
    """With 7 days, the cutoff for run date 2026-11-20 is 2026-11-13."""
    rows = [
        {"first_name": "Out", "joined_on": "2026-11-12"},
        {"first_name": "In", "joined_on": "2026-11-13"},
    ]
    recent = joined_in_last_days(rows, date(2026, 11, 20), days=7)
    assert [row["first_name"] for row in recent] == ["In"]


# --- Next send date: first Monday of the next month ---------------------------


def test_next_send_after_20_november_2026_is_7_december() -> None:
    """Owner's spec. 1 Dec 2026 is a Tuesday, so the first Monday is the 7th."""
    assert next_send_date(date(2026, 11, 20)) == date(2026, 12, 7)


def test_next_send_after_7_december_2026_is_4_january_2027() -> None:
    """Owner's spec. Year end: December rolls over to January of the next year.

    Also: 7 Dec is itself a first Monday, but the rule says NEXT month.
    """
    assert next_send_date(date(2026, 12, 7)) == date(2027, 1, 4)


def test_next_send_from_last_day_of_the_year() -> None:
    """Year end: 31 Dec 2026 -> first Monday of January 2027."""
    assert next_send_date(date(2026, 12, 31)) == date(2027, 1, 4)


def test_next_send_when_the_month_starts_on_a_monday() -> None:
    """Month end. 1 Feb 2027 is a Monday, so the 1st itself is the answer.

    This catches an off-by-one that would skip to 8 Feb.
    """
    assert next_send_date(date(2027, 1, 31)) == date(2027, 2, 1)


def test_next_send_from_leap_day() -> None:
    """Leap day 29 Feb 2028 -> March 2028. 1 March 2028 is a Wednesday."""
    assert next_send_date(date(2028, 2, 29)) == date(2028, 3, 6)


# --- Command line -------------------------------------------------------------


def test_subscribers_command_lists_recent_subscribers(
    capsys: pytest.CaptureFixture[str],
) -> None:
    main(
        [
            "subscribers",
            "--since-days",
            "30",
            "--run-date",
            "2026-11-20",
            "--file",
            str(DATA_FILE),
        ]
    )
    printed = capsys.readouterr().out
    assert "2026-10-22 Dana Whitfield" in printed
    assert printed.strip().endswith("Total: 6")


def test_next_send_command_prints_the_date(
    capsys: pytest.CaptureFixture[str],
) -> None:
    main(["next-send", "--run-date", "2026-11-20"])
    assert capsys.readouterr().out.strip() == "2026-12-07"
