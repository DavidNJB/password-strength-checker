# Password Strength Checker

A command-line tool written in Python that rates how strong a password is and suggests how to improve it. Strength is based on password entropy (length and character variety), with an extra check against a list of very common passwords.

## Features

- Rates passwords as **Very Weak, Weak, Good, Strong or Very Strong**
- Calculates **entropy** from the password length and the types of characters used
- Flags common passwords such as `123456` and `password` immediately
- Gives specific suggestions: use more characters, or add lowercase, uppercase, numbers or special characters
- Includes a **unit test suite**
- ASCII-art banner using `pyfiglet`

## How it works

**Entropy** estimates how hard a password is to guess by brute force:

```
entropy = length × log2(charset_size)
```

The character set grows with each type of character the password contains (lowercase, uppercase, digits, symbols). The result decides the rating:

| Entropy (bits) | Rating |
|---|---|
| above 60 | Very Strong |
| above 50 | Strong |
| above 40 | Good |
| above 28 | Weak |
| common-password match | Very Weak |

## Requirements

- Python 3.9 or newer
- [pyfiglet](https://pypi.org/project/pyfiglet/)

## Installation

```bash
git clone https://github.com/DavidNJB/password-strength-checker.git
cd password-strength-checker
pip install pyfiglet
```

## Usage

```bash
python main.py
```

Enter a password when prompted and the program prints its rating and suggestions.

### Example

```
Enter Password: Abc12345

Password Strength: Good
Suggestions to improve:
- Consider using 12+ for better security
- Add special characters (!@#$%^&*()_+).
```

## Running the tests

```bash
python -m unittest Test_Case -v
```

The tests cover common passwords, each strength level, and the entropy calculation.

## Project structure

| File | Purpose |
|---|---|
| `main.py` | Program entry point: reads a password and prints the result |
| `Password_Strength_Checker.py` | Rating logic, suggestions and the common-password list |
| `Calculate_Entropy.py` | Entropy calculation |
| `Test_Case.py` | Unit tests |

## Limitations

- The common-password list is very short, so many weak passwords are not caught
- Entropy treats every character as random, so predictable patterns such as `Abc12345` or keyboard sequences can score higher than they deserve
- It doesn't check passwords against dictionaries or leaked-password databases
- The password is typed in the clear, so use it only for testing and never enter a real password you use

## Ideas for improvement

- Load a larger common-password list from a file
- Detect patterns such as sequences, repeated characters and keyboard walks
- Hide the input with `getpass`
- Add a simple GUI or web version

## Author

[DavidNJB](https://github.com/DavidNJB)
