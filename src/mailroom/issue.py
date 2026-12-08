"""Check a newsletter issue before it is sent."""

SUBJECT_PREFIX = "Subject:"
SUBJECT_MAX_LENGTH = 50


def check_subject(issue_text: str) -> list[str]:
    """Return the problems with the issue's Subject line. Empty means it is OK.

    An issue must start with the Subject line, so only the first line is
    read. A `Subject:` line further down counts as missing. The subject is
    the text after `Subject:`. Surrounding spaces are not counted, so only
    spaces means empty.
    """
    lines = issue_text.splitlines()
    first_line = lines[0] if lines else ""
    if not first_line.startswith(SUBJECT_PREFIX):
        return ["Subject line is missing"]
    subject = first_line.removeprefix(SUBJECT_PREFIX).strip()
    if not subject:
        return ["Subject is empty"]
    if len(subject) > SUBJECT_MAX_LENGTH:
        return [
            f"Subject is too long: {len(subject)} characters, "
            f"the limit is {SUBJECT_MAX_LENGTH}"
        ]
    return []


def check_issue(subject: str, body: str) -> list[str]:
    """Return a list of problems with the issue. An empty list means it is OK.

    Text that is only spaces counts as empty, because it looks empty to a reader.
    """
    problems: list[str] = []
    if not subject.strip():
        problems.append("Subject is empty")
    if not body.strip():
        problems.append("Body is empty")
    return problems
