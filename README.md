# Password Generator

## Overview

For my IS 4010 final project, I decided to create a random password generator using Python. I wanted to create something simple that I could actually see myself using outside of this class.

This application allows users to generate random passwords directly from the terminal. Users can change the length of their passwords, generate multiple passwords at once, and choose whether they want to allow uppercase letters, numbers, or special characters. I used Python's secrets module to make the password generation more secure.

## Installation

You will need Git, Python 3.12 or newer, and uv to run this project.

If you do not already have uv installed, installation instructions can be found here:
https://docs.astral.sh/uv/getting-started/installation/

First, clone the repository and navigate to the project folder:

```bash
git clone https://github.com/sydneymackay/password-generator.git
cd password-generator
```

Next, install the dependencies:

```bash
uv sync --locked
```

## Usage

To generate a password with the default settings, run:

```bash
uv run password-generator
```

This will generate one random password that is 16 characters long.

There are also several arguments that can be used to customize the password:

| Argument | Description |
| --- | --- |
| --length | Changes the length of the password |
| --count | Changes the number of passwords generated |
| --no-uppercase | Removes uppercase letters |
| --no-numbers | Removes numbers |
| --no-symbols | Removes special characters |
| --help | Displays the available options |

## Examples

### Example 1: Change the password length

```bash
uv run password-generator --length 20
```

This will generate one random password that is 20 characters long.

### Example 2: Generate multiple passwords

```bash
uv run password-generator --length 12 --count 3
```

This will generate three random passwords that are each 12 characters long.

### Example 3: Generate a password with only lowercase letters

```bash
uv run password-generator --no-uppercase --no-numbers --no-symbols
```

This will generate a 16-character password containing only lowercase letters.

### Example 4: Enter an invalid password length

```bash
uv run password-generator --length -5
```

Instead of crashing, the program will display the following error message:

```text
password-generator: error: Password length must be greater than zero.
```

Since the passwords are randomly generated, the actual output will vary.

## Testing

I included 12 automated tests using pytest to make sure the application works as intended. These tests check password lengths, character restrictions, multiple-password generation, and how the program handles invalid inputs.

To run the tests, use:

```bash
uv run pytest -v
```

All 12 tests passed during local testing.

## GitHub Actions

I also set up a GitHub Actions workflow that automatically runs the tests every time changes are pushed to the main branch. This helps make sure that any changes made to the project do not break its existing functionality.

## Limitations and Future Improvements

One limitation of the current application is that allowing a certain character type does not guarantee that it will appear in every password. The application also allows users to generate very short passwords, which would not be recommended for actual accounts.

If I were to continue working on this project, I would like to add a password strength rating and give users the option to require certain character types in their passwords.
