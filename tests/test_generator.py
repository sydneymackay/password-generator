import string

import pytest

from password_generator.generator import generate_password


def test_default_length():
    password = generate_password()
    assert len(password) == 16


def test_custom_length():
    password = generate_password(length=24)
    assert len(password) == 24


def test_no_uppercase():
    password = generate_password(include_uppercase=False)
    assert not any(char.isupper() for char in password)


def test_no_numbers():
    password = generate_password(include_numbers=False)
    assert not any(char.isdigit() for char in password)


def test_no_symbols():
    password = generate_password(include_symbols=False)
    assert not any(char in string.punctuation for char in password)


def test_lowercase_only():
    password = generate_password(
        include_uppercase=False,
        include_numbers=False,
        include_symbols=False,
    )
    assert all(char in string.ascii_lowercase for char in password)


def test_zero_length():
    with pytest.raises(ValueError):
        generate_password(length=0)


def test_negative_length():
    with pytest.raises(ValueError):
        generate_password(length=-5)


def test_single_character():
    password = generate_password(length=1)
    assert len(password) == 1
