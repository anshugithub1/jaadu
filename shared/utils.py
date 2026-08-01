from __future__ import annotations

import secrets
import string
from datetime import UTC, datetime


def utc_timestamp() -> str:
    """
    Return an ISO-8601 UTC timestamp.
    """

    return datetime.now(UTC).isoformat()


def generate_pairing_code(length: int = 6) -> str:
    """
    Generate a numeric pairing code.
    """

    alphabet = string.digits

    return "".join(
        secrets.choice(alphabet)
        for _ in range(length)
    )


def generate_pairing_key(length: int = 32) -> str:
    """
    Generate a cryptographically secure pairing key.
    """

    alphabet = (
        string.ascii_letters
        + string.digits
    )

    return "".join(
        secrets.choice(alphabet)
        for _ in range(length)
    )