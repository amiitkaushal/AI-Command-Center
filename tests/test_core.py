"""
test_core.py — an automated test for app/core.py.

Run all tests with:   python -m pytest

HOW A TEST WORKS: we call our function and `assert` (demand) that it
returns what we expect. If it does, the test passes (green). If not,
pytest tells us exactly what went wrong. Tests let you change code later
with confidence that you did not break anything.
"""

from app.core import get_welcome_message


def test_welcome_message_is_not_empty():
    """The welcome message should never be empty."""
    message = get_welcome_message()
    assert message != ""


def test_welcome_message_mentions_command_center():
    """The welcome message should name the app."""
    message = get_welcome_message()
    assert "Command Center" in message
