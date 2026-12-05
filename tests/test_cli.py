import sys

import pytest

from password_generator import main


def test_multiple_passwords(monkeypatch, capsys):
    monkeypatch.setattr(
        sys, "argv",
        ["password-generator", "--length", "12", "--count", "3"]
    )

    main()

    passwords = capsys.readouterr().out.splitlines()

    assert len(passwords) == 3
    assert all(len(password) == 12 for password in passwords)


def test_invalid_count(monkeypatch, capsys):
    monkeypatch.setattr(
        sys, "argv",
        ["password-generator", "--count", "0"]
    )

    with pytest.raises(SystemExit) as error:
        main()

    assert error.value.code == 2
    assert "Password count must be greater than zero." in capsys.readouterr().err


def test_invalid_length(monkeypatch, capsys):
    monkeypatch.setattr(
        sys, "argv",
        ["password-generator", "--length", "-5"]
    )

    with pytest.raises(SystemExit) as error:
        main()

    assert error.value.code == 2
    assert "Password length must be greater than zero." in capsys.readouterr().err
