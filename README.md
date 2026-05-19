# 🔐 Password Generator

A simple and clean command-line **Password Generator** built with Python. No external libraries needed — runs out of the box!

## Features
- ✅ Choose password **length** (4 to 64 characters)
- ✅ Choose character types: **Uppercase, Lowercase, Digits, Symbols**
- ✅ Displays **password strength** (Weak → Very Strong)
- ✅ **Save** generated passwords to a history file
- ✅ **View** or **Clear** password history
- ✅ Built with Python standard library only (`random`, `string`, `os`)

## How to Run

Make sure you have Python installed, then run:

```bash
python password_generator.py
```

## Example
```
========================================
       🔐 Password Generator
========================================
  1. Generate a new password
  2. View password history
  3. Clear password history
  4. Exit
========================================

  Length (4 - 64): 16
  Include uppercase letters? (y/n): y
  Include lowercase letters? (y/n): y
  Include digits? (y/n): y
  Include symbols? (y/n): y

  ✅ Generated Password: aB3$kL9!mZ2@xQr7
  📊 Strength: Very Strong 💪
```

## Concepts Used
- Functions & Modular Code
- String Manipulation (`string` module)
- Randomness (`random` module)
- File Handling (reading/writing `.txt`)
- Input Validation
- Standard Library only (no pip needed!)
