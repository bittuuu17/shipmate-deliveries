import pytest
from user_service import send_welcome_email, _get_user, UserNotFoundError


def test_send_welcome_email_success():
    """Test that send_welcome_email works for existing users."""
    assert send_welcome_email(1) == "welcome sent to alex@example.com"
    assert send_welcome_email(2) == "welcome sent to sam@example.com"


def test_send_welcome_email_raises_not_found():
    """Test that send_welcome_email raises UserNotFoundError for non-existing users."""
    with pytest.raises(UserNotFoundError):
        send_welcome_email(999)


def test_get_user_returns_none_for_nonexistent():
    """Test that _get_user returns None for non-existing user IDs."""
    assert _get_user(999) is None
