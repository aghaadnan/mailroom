"""Read the subscriber list from a CSV file."""

import csv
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
