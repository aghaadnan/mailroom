"""Read the subscriber list from a CSV file."""

import csv
from pathlib import Path


def read_subscribers(path: Path) -> list[dict[str, str]]:
    """Return one dictionary per subscriber, keyed by the CSV header names."""
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))
