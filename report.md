# ShipMate delivery report — project 5103

- **Job:** `5103-1cd54b83`
- **Title:** Fix: NoneType has no attribute email
- **Model:** `qwen/qwen3-coder`
- **Iterations used:** 1 / 3
- **Cost:** $0.0007 (cap $0.50)
- **LLM calls:** 2
- **Sandbox:** e2b
- **Tests passed:** True

## Requirements (summary)

# 5103 — Fix: NoneType has no attribute 'email' in user service

A small, isolated bug fix in a tiny Python module. **The buggy source is provided below.** No refactor; minimal change.

## Buggy source (as-is from the client)
```python
# user_service.py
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
    # BUG: crashes with AttributeError when user is None
    return f"welcome sent to {user.email}"
```

## Observed crash
```
Traceback (most recent call last):
  File "...", line 1, in <module>
    send_welcome_email(999)
  File "user_service.py", line 22, in send_welcome_email
    return f"welcome sent to {user.email}"
AttributeError: 'NoneType' object has no attribute 'email'
```

## Fix requirements
1. `send_welcome_email(user_id)` must raise `UserNotFoundError` when no user exists, **not** `AttributeError`.
2. `_get_user` must stay backwards compatible: it still returns `User | None`.
3. The happy path (`send_welcome_email(1)` → `"welcome sent to alex@example.com"`) must still work.
4. Do not change the module's public API beyond fixing the b

## Traceability

| Artifact | Path |
|---|---|
| frozen test | `test_user_service.py` |
| source | `user_service.py` |

## Last test output (tail)

```
...                                                                      [100%]
3 passed in 0.01s

```

## Human gate

A pull request has been opened (or stubbed). **ShipMate cannot approve its own delivery.**
Merge the PR on GitHub, then click **Approve** in the ShipMate UI to mark this job done.

