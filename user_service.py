from dataclasses import dataclass

class UserNotFoundError(Exception):
    """Raised when a user_id has no matching record."""

@dataclass
class User:
    id: int
    email: str

_USERS = {
    1: User(1, "alex@example.com"),
    2: User(2, "sam@example.com"),
}

def _get_user(user_id: int) -> User | None:
    return _USERS.get(user_id)

def send_welcome_email(user_id: int) -> str:
    """Return the destination address so callers can log or audit it."""
    user = _get_user(user_id)
    if user is None:
        raise UserNotFoundError()
    return f"welcome sent to {user.email}"
