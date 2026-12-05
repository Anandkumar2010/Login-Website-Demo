# Login Website Demo

A beginner-friendly Python project that demonstrates a simple **account creation flow in the terminal**. The program asks for a first name, checks a proposed username against a list, validates a password against a few basic rules, and appends the account details to a local text file.

> **Project scope:** The repository name says "Website", but the current implementation is a command-line Python program. It does not include a website, web server, database, or sign-in system.

## Features

- Greets the user and asks for their first name.
- Checks a new username against a list of reserved usernames.
- Checks password length, digits, and special characters.
- Gives feedback when a password does not meet the basic requirements.
- Saves the account details to `users.txt`.
- Creates `users.txt` automatically when the program first writes an account.

## Python concepts demonstrated

- Variables, strings, lists, and formatted strings
- `if`, `elif`, and `else` statements
- `while` loops and `break` / `continue`
- User input with `input()` and output with `print()`
- File existence checks with `os.path.exists()`
- Reading and appending text files with `open()`
- String checks with `any()` and `string.punctuation`

## Requirements

- Python 3
- No third-party packages are required.

## Run the project

1. Clone this repository:

   ~~~bash
   git clone https://github.com/Anandkumar2010/Login-Website-Demo.git
   ~~~

2. Open the project folder:

   ~~~bash
   cd Login-Website-Demo
   ~~~

3. Run the program:

   ~~~bash
   python3 main.py
   ~~~

4. Follow the prompts in your terminal.

## Password rules in this demo

The program accepts a password when all of the following are true:

| Rule | Requirement |
|---|---|
| Minimum length | At least 10 characters |
| Number | At least one digit (`0`–`9`) |
| Special character | At least one punctuation character from `string.punctuation` |

These are only basic practice rules. They are not a complete password-security policy.

## Data storage

After an account is created, its details are appended to `users.txt` in the project folder. The file is generated locally when the program runs; it is not required to start with an existing data file.

**Do not commit or share `users.txt`.** This learning project writes passwords as plain text. The included `.gitignore` excludes the file from normal Git commits, but always check your Git changes before publishing.

## Known limitations

This version is intentionally kept as a beginner practice project. Its current limitations include:

- **Plain-text password storage:** Passwords are written directly to `users.txt`. This is not safe for real accounts. Use only a made-up test password that you do not use anywhere else.
- **Username loading mismatch:** The file-reading condition checks for `User_Name: ` (with an underscore), while the save statement writes `User Name: ` (with a space). Because those labels do not match, usernames from earlier runs are not loaded as intended.
- **No actual website or login:** The program runs in the terminal and creates an account record. It does not authenticate users or manage sessions.
- **Basic validation only:** Username and password checks are limited to the rules implemented in this script.

## Possible future improvements

- Correct the saved-username label mismatch.
- Store password hashes using a purpose-built password-hashing library instead of storing passwords directly.
- Add more robust input validation and clearer error handling.
- Use a database for account records.
- Build a web interface and connect it to a secure backend if the project is later expanded into an actual website.

## Purpose

This project is part of my Python learning journey and is intended to practise programming fundamentals, control flow, input validation, and file handling through a small, practical exercise.
