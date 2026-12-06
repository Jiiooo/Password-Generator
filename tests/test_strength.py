import math

import pytest

from passwordgen.generator import CharClass
from passwordgen.strength import Level, human_bits, level_for, random_bits


def test_random_bits():
    assert random_bits(10, [CharClass.DIGITS]) == pytest.approx(10 * math.log2(10))
    assert random_bits(10, []) == 0


def test_repeated_characters_earn_little():
    assert human_bits("aaaaaaaaaaaa") < human_bits("kucingoranye")
    assert human_bits("") == 0


@pytest.mark.parametrize(
    ("bits", "level"),
    [
        (0, Level.VERY_WEAK),
        (35.9, Level.VERY_WEAK),
        (36, Level.WEAK),
        (50, Level.FAIR),
        (70, Level.STRONG),
        (100, Level.VERY_STRONG),
    ],
)
def test_level_thresholds(bits, level):
    assert level_for(bits) is level
