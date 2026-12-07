"""Read the subscriber list from a CSV file."""

import csv
from datetime import date, timedelta
from pathlib import Path


def read_subscribers(path: Path) -> list[dict[str, str]]:
    """Return one dictionary per subscriber, keyed by the CSV header names."""
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def count_by_group(rows: list[dict[str, str]]) -> dict[str, int]:
    """Return how many subscribers belong to each group."""
    counts: dict[str, int] = {}
    for row in rows:
        group = row["group"]
        counts[group] = counts.get(group, 0) + 1
    return counts


def format_report(rows: list[dict[str, str]]) -> str:
    """Return the total, then one 'group: count' line per group."""
    lines = [f"Total: {len(rows)}"]
    for group, count in count_by_group(rows).items():
        lines.append(f"{group}: {count}")
    return "\n".join(lines)


def joined_in_last_days(
    rows: list[dict[str, str]], run_date: date, days: int
) -> list[dict[str, str]]:
    """Return the rows that joined on or after the cutoff day (run date - days).

    The run date is passed in. This function never reads today's date.
    """
    cutoff = run_date - timedelta(days=days)
    # The rule line: the cutoff day itself counts, so >= and not >.
    return [row for row in rows if date.fromisoformat(row["joined_on"]) >= cutoff]


def format_recent(rows: list[dict[str, str]]) -> str:
    """Return one 'YYYY-MM-DD First Last' line per row, oldest first, then the total.

    ISO dates sort correctly as plain text, so no conversion is needed to sort.
    """
    ordered = sorted(rows, key=lambda row: row["joined_on"])
    lines = [f"{r['joined_on']} {r['first_name']} {r['last_name']}" for r in ordered]
    lines.append(f"Total: {len(rows)}")
    return "\n".join(lines)
