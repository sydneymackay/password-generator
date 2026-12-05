import secrets
import string


def generate_password(
    length=16,
    include_uppercase=True,
    include_numbers=True,
    include_symbols=True,
):
    """Generate a random password using the selected character types."""

    if length < 1:
        raise ValueError("Password length must be greater than zero.")

    characters = string.ascii_lowercase

    if include_uppercase:
        characters += string.ascii_uppercase

    if include_numbers:
        characters += string.digits

    if include_symbols:
        characters += string.punctuation

    password = "".join(
        secrets.choice(characters) for _ in range(length)
    )

    return password
