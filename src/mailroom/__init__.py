import sys
from pathlib import Path

from mailroom.subscribers import format_report, read_subscribers

DEFAULT_FILE = Path("data/subscribers.csv")


def main(argv: list[str] | None = None) -> None:
    """Print the subscriber count report for a CSV file.

    Pass a path as the first argument, or leave it out to use the default file.
    """
    args = sys.argv[1:] if argv is None else argv
    path = Path(args[0]) if args else DEFAULT_FILE
    print(format_report(read_subscribers(path)))
