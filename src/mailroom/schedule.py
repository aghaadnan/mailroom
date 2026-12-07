"""Work out when the next issue is sent."""

from datetime import date, timedelta

MONDAY = 0  # date.weekday() counts Monday as 0 and Sunday as 6


def next_send_date(run_date: date) -> date:
    """Return the first Monday of the month after run_date.

    The run date is passed in. This function never reads today's date.
    """
    # Step 1: the first day of the next month. December rolls over to January.
    if run_date.month == 12:
        first_of_next_month = date(run_date.year + 1, 1, 1)
    else:
        first_of_next_month = date(run_date.year, run_date.month + 1, 1)

    # Step 2 (the rule line): how many days forward to reach a Monday.
    # % 7 turns "Monday minus the 1st's weekday" into 0..6, so a month that
    # already starts on a Monday moves 0 days.
    days_to_monday = (MONDAY - first_of_next_month.weekday()) % 7
    return first_of_next_month + timedelta(days=days_to_monday)
