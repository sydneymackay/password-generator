import argparse

from password_generator.generator import generate_password


def main():
    parser = argparse.ArgumentParser(
        description="Generate customizable random passwords."
    )

    parser.add_argument(
        "--length", type=int, default=16,
        help="Password length (default: 16)"
    )

    parser.add_argument(
        "--count", type=int, default=1,
        help="Number of passwords to generate (default: 1)"
    )

    parser.add_argument(
        "--no-uppercase", action="store_true",
        help="Exclude uppercase letters"
    )

    parser.add_argument(
        "--no-numbers", action="store_true",
        help="Exclude numbers"
    )

    parser.add_argument(
        "--no-symbols", action="store_true",
        help="Exclude symbols"
    )

    args = parser.parse_args()

    if args.length < 1:
        parser.error("Password length must be greater than zero.")

    if args.count < 1:
        parser.error("Password count must be greater than zero.")

    for _ in range(args.count):
        password = generate_password(
            length=args.length,
            include_uppercase=not args.no_uppercase,
            include_numbers=not args.no_numbers,
            include_symbols=not args.no_symbols,
        )

        print(password)
