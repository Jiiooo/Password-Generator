import itertools

import pytest

from passwordgen import generator
from passwordgen.generator import (
    MAX_LENGTH,
    MIN_LENGTH,
    CharClass,
    generate_password,
    strengthen_password,
)

ALL_COMBINATIONS = [
    combo
    for size in range(1, len(CharClass) + 1)
    for combo in itertools.combinations(CharClass, size)
]


@pytest.mark.parametrize("classes", ALL_COMBINATIONS)
@pytest.mark.parametrize("length", [MIN_LENGTH, 16, MAX_LENGTH])
def test_length_and_alphabet(length, classes):
    password = generate_password(length, classes)
    allowed = set("".join(c.value for c in classes))
    assert len(password) == length
    assert set(password) <= allowed
    for char_class in classes:
        assert set(password) & set(char_class.value)


def test_passwords_differ():
    assert len({generate_password(20, CharClass) for _ in range(50)}) == 50


def test_uses_secrets_for_every_character(monkeypatch):
    monkeypatch.setattr(generator.secrets, "choice", lambda seq: seq[0])
    assert generate_password(5, [CharClass.DIGITS]) == "00000"


def test_no_class_selected():
    with pytest.raises(ValueError):
        generate_password(10, [])


def test_length_too_short():
    with pytest.raises(ValueError):
        generate_password(3, CharClass)


def test_duplicate_classes_count_once():
    assert len(generate_password(1, [CharClass.DIGITS, CharClass.DIGITS])) == 1


def test_strengthen_keeps_original_prefix():
    result = strengthen_password("kucing", 8, [CharClass.DIGITS])
    assert result.startswith("kucing")
    assert len(result) == 14
    assert result[6:].isdigit()


def test_strengthen_rejects_empty_password():
    with pytest.raises(ValueError):
        strengthen_password("", 8, CharClass)
