# Login Name Generation and Password Validation

A beginner Python command-line project based on introductory coursework exercises. It demonstrates string slicing, functions, loops, conditional statements, and character checks.

## Features
- Generate a login name using the first 3 characters of a first name, first 3 characters of a last name, and final 3 characters of an ID number.
- Validate a password: **at least 7 characters**, **one uppercase letter**, **one lowercase letter**, and **one digit**.
- Re-prompt when a password fails validation.
- Run both examples from a simple menu.

## Run
Requires Python 3; no external packages.

```bash
python main.py
```

You can also run the password prompt directly with `python validate_password.py`.

### Example
- First name: `Maria`, last name: `Andersson`, ID: `123456` → `MarAnd456`
- `Abc1234` passes the password rule; `abc1234` does not (no uppercase letter).

## What this project is not
**This is not an authentication or account-management system.** It does not create user accounts, store passwords, sign anyone in, hash passwords, or connect to a database. The seven-character rule reflects a basic course exercise, not modern production password-security guidance. Do not enter real passwords into practice applications.

## Learning notes
The original coursework's password function could return `None` for passwords shorter than seven characters. The revised function always returns a Boolean. The menu and clearer prompts were added with AI assistance.

## Attribution
Adapted from introductory Python coursework exercises. Confirm course sharing permissions before publishing coursework code.
