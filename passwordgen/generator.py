"""Cryptographically secure password generation."""

from __future__ import annotations

import secrets
import string
from collections.abc import Iterable
from enum import Enum

MIN_LENGTH = 4
MAX_LENGTH = 100


class CharClass(Enum):
    """A group of characters that can be switched on or off."""

    UPPERCASE = string.ascii_uppercase
    LOWERCASE = string.ascii_lowercase
    DIGITS = string.digits
    SYMBOLS = string.punctuation


def generate_password(length: int, classes: Iterable[CharClass]) -> str:
    """Return a random password with at least one character of every class.

    Raises:
        ValueError: if no class is selected or ``length`` is too short to
            hold one character of each selected class.
    """
    selected = list(dict.fromkeys(classes))
    if not selected:
        raise ValueError("select at least one character class")
    if length < len(selected):
        raise ValueError("length is shorter than the number of classes")

    pool = "".join(c.value for c in selected)
    chars = [secrets.choice(c.value) for c in selected]
    chars += [secrets.choice(pool) for _ in range(length - len(selected))]
    # Move the guaranteed characters away from the front.
    secrets.SystemRandom().shuffle(chars)
    return "".join(chars)


def strengthen_password(
    existing: str, extra_length: int, classes: Iterable[CharClass]
) -> str:
    """Append a random suffix of ``extra_length`` characters to ``existing``."""
    if not existing:
        raise ValueError("existing password is empty")
    return existing + generate_password(extra_length, classes)
