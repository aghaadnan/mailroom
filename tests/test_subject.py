"""Tests for check_subject, which checks the Subject line of an issue file.

Written BEFORE the code (Test-Driven Generation). The cases and the expected
answers were chosen by the owner. Rule from docs/email-rules.md: an issue
starts with a line `Subject: ...` of 50 characters or fewer.
"""

from mailroom.issue import check_subject

# The rest of a small issue, so each test looks like a real issue file.
REST_OF_ISSUE = "Preview: Patches for your team.\n\nHi {{first_name}},\n"


def test_normal_subject_has_no_problems() -> None:
    issue_text = "Subject: The Steep Club opens Monday\n" + REST_OF_ISSUE
    assert check_subject(issue_text) == []


def test_subject_of_exactly_50_characters_has_no_problems() -> None:
    """50 is the limit, and the limit itself is allowed."""
    subject = "Custom embroidered patches, designed for your team"
    assert len(subject) == 50  # guard: the test data really is 50 long
    issue_text = f"Subject: {subject}\n" + REST_OF_ISSUE
    assert check_subject(issue_text) == []


def test_subject_of_51_characters_is_too_long() -> None:
    """One character over the limit is one problem."""
    subject = "Custom embroidered patches, made just for your team"
    assert len(subject) == 51  # guard: the test data really is 51 long
    issue_text = f"Subject: {subject}\n" + REST_OF_ISSUE
    assert check_subject(issue_text) == [
        "Subject is too long: 51 characters, the limit is 50"
    ]


def test_empty_subject_is_a_problem() -> None:
    issue_text = "Subject:\n" + REST_OF_ISSUE
    assert check_subject(issue_text) == ["Subject is empty"]


def test_subject_of_only_spaces_is_empty() -> None:
    """Only spaces looks empty to a reader, so it counts as empty."""
    issue_text = "Subject:     \n" + REST_OF_ISSUE
    assert check_subject(issue_text) == ["Subject is empty"]


def test_issue_without_a_subject_line_is_a_problem() -> None:
    assert check_subject(REST_OF_ISSUE) == ["Subject line is missing"]


def test_subject_line_that_is_not_first_counts_as_missing() -> None:
    """The rule says an issue STARTS with the Subject line."""
    issue_text = REST_OF_ISSUE + "Subject: The Steep Club opens Monday\n"
    assert check_subject(issue_text) == ["Subject line is missing"]
