"""Rough password strength estimate, expressed in bits of entropy."""

from __future__ import annotations

import math
from collections.abc import Iterable
from enum import IntEnum

from .generator import CharClass

# A password typed by a person is far more predictable than a random one,
# so each of its characters is credited with only this many bits.
HUMAN_BITS_PER_CHAR = 2.0


class Level(IntEnum):
    """Strength levels, weakest first."""

    VERY_WEAK = 0
    WEAK = 1
    FAIR = 2
    STRONG = 3
    VERY_STRONG = 4


# Lower bound in bits for each level above VERY_WEAK.
_THRESHOLDS = ((100, Level.VERY_STRONG), (70, Level.STRONG), (50, Level.FAIR), (36, Level.WEAK))


def random_bits(length: int, classes: Iterable[CharClass]) -> float:
    """Entropy of ``length`` characters drawn uniformly from ``classes``."""
    pool = sum(len(c.value) for c in set(classes))
    return length * math.log2(pool) if pool else 0.0


def human_bits(password: str) -> float:
    """Conservative estimate for a password chosen by a person."""
    # Counting distinct characters keeps "aaaaaaaa" from scoring like a word.
    return min(len(password), 2 * len(set(password))) * HUMAN_BITS_PER_CHAR


def level_for(bits: float) -> Level:
    """Map an entropy estimate to a strength level."""
    for minimum, level in _THRESHOLDS:
        if bits >= minimum:
            return level
    return Level.VERY_WEAK
