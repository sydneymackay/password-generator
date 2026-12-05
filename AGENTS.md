# Agent Instructions

## Project Overview

This project is a random password generator written in Python. It allows users to generate passwords from the terminal and customize their length, quantity, and character types.

## Setup and Usage

This project uses Python and uv to manage dependencies.

To install the dependencies, run:

```bash
uv sync --locked
```

To run the password generator, use:

```bash
uv run password-generator
```

To view all available options, use:

```bash
uv run password-generator --help
```

## Running Tests

This project uses pytest for automated testing.

To run all tests, use:

```bash
uv run pytest -v
```

All tests should pass before committing any changes.

## Project Structure

- src/password_generator/generator.py: Contains the password generation logic.
- src/password_generator/__init__.py: Handles command-line arguments and user input.
- tests/test_generator.py: Contains tests for the password generator.
- tests/test_cli.py: Contains tests for the command-line interface.
- .github/workflows/tests.yml: Automatically runs tests when changes are pushed to main.
- pyproject.toml: Contains project settings and dependencies.
- README.md: Explains how to install and use the application.
- AI_USAGE.md: Documents how AI was used throughout development.

## Coding Conventions

- Keep the code simple, readable, and organized.
- Use snake_case when naming variables and functions.
- Keep password generation logic separate from the command-line interface.
- Add or update tests when changing existing functionality.
- Use clear commit messages that describe what was changed.
- Update the README if any commands or features change.

## Important Guidelines

- Continue using Python's secrets module for random password generation.
- Do not remove existing input validation.
- Do not remove or weaken tests just to make them pass.
- Do not save or commit generated passwords to the repository.
- Keep the GitHub Actions workflow working so tests continue to run automatically.
