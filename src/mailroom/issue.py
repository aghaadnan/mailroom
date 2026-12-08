"""Check a newsletter issue before it is sent."""

SUBJECT_PREFIX = "Subject:"
SUBJECT_MAX_LENGTH = 50


def check_subject(issue_text: str) -> list[str]:
    """Return the problems with the issue's Subject line. Empty means it is OK.

    The subject is the text after `Subject:` on the first line that starts
    with it. Surrounding spaces are not counted, so only spaces means empty.
    """
    for line in issue_text.splitlines():
        if line.startswith(SUBJECT_PREFIX):
            subject = line.removeprefix(SUBJECT_PREFIX).strip()
            if not subject:
                return ["Subject is empty"]
            if len(subject) > SUBJECT_MAX_LENGTH:
                return [
                    f"Subject is too long: {len(subject)} characters, "
                    f"the limit is {SUBJECT_MAX_LENGTH}"
                ]
            return []
    return ["Subject line is missing"]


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
