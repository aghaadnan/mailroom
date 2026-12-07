"""Check a newsletter issue before it is sent."""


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
