import argparse
import sys
from datetime import UTC, date, datetime
from pathlib import Path

from mailroom.schedule import next_send_date
from mailroom.subscribers import (
    format_recent,
    format_report,
    joined_in_last_days,
    read_subscribers,
)

DEFAULT_FILE = Path("data/subscribers.csv")
COMMANDS = {"subscribers", "next-send"}


def today_utc() -> date:
    """Return today's calendar day in UTC.

    This is the ONLY place in Mailroom that reads today's date. Everything
    else receives the run date as an argument.
    """
    return datetime.now(UTC).date()


def build_parser() -> argparse.ArgumentParser:
    """Describe the commands and options that Mailroom understands."""
    parser = argparse.ArgumentParser(prog="mailroom")
    commands = parser.add_subparsers(dest="command", required=True)

    subscribers = commands.add_parser(
        "subscribers", help="List subscribers who joined recently."
    )
    subscribers.add_argument("--since-days", type=int, required=True)
    subscribers.add_argument("--run-date", type=date.fromisoformat, default=None)
    subscribers.add_argument("--file", type=Path, default=DEFAULT_FILE)

    next_send = commands.add_parser(
        "next-send", help="Print the next send date (first Monday of next month)."
    )
    next_send.add_argument("--run-date", type=date.fromisoformat, default=None)

    return parser


def run_command(args: list[str]) -> None:
    """Run one of the named commands, for example 'next-send'."""
    options = build_parser().parse_args(args)
    run_date: date = options.run_date or today_utc()

    if options.command == "subscribers":
        rows = read_subscribers(options.file)
        print(format_recent(joined_in_last_days(rows, run_date, options.since_days)))
    elif options.command == "next-send":
        print(next_send_date(run_date).isoformat())


def main(argv: list[str] | None = None) -> None:
    """Run a command, or print the subscriber count report.

    With a command name first ('subscribers' or 'next-send'), run that command.
    Otherwise, pass a CSV path as the first argument, or leave it out to use
    the default file, and get the count report.
    """
    args = sys.argv[1:] if argv is None else argv
    if args and args[0] in COMMANDS:
        run_command(args)
        return
    path = Path(args[0]) if args else DEFAULT_FILE
    print(format_report(read_subscribers(path)))
