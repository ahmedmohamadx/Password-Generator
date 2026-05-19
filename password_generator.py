import random
import string
import os

# ========================================
# Password Generator - Python Project
# ========================================

HISTORY_FILE = "password_history.txt"


def get_characters(use_upper, use_lower, use_digits, use_symbols):
    """Build the character pool based on user choices."""
    pool = ""
    if use_upper:
        pool += string.ascii_uppercase
    if use_lower:
        pool += string.ascii_lowercase
    if use_digits:
        pool += string.digits
    if use_symbols:
        pool += string.punctuation
    return pool


def generate_password(length, pool):
    """Generate a random password from the given character pool."""
    password = ""
    for _ in range(length):
        password += random.choice(pool)
    return password


def check_strength(password):
    """Evaluate the strength of the generated password."""
    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_symbol = any(c in string.punctuation for c in password)

    score = sum([has_upper, has_lower, has_digit, has_symbol])
    length = len(password)

    if length < 6:
        return "Very Weak 🔴"
    elif length < 10 and score < 3:
        return "Weak 🟠"
    elif score >= 2 and length >= 8:
        return "Medium 🟡"
    elif score >= 3 and length >= 12:
        return "Strong 🟢"
    elif score == 4 and length >= 16:
        return "Very Strong 💪"
    else:
        return "Medium 🟡"


def save_to_history(password):
    """Save the generated password to a history file."""
    with open(HISTORY_FILE, "a") as f:
        f.write(password + "\n")
    print(f"  [Saved] Password saved to '{HISTORY_FILE}'")


def view_history():
    """Display all previously saved passwords."""
    if not os.path.exists(HISTORY_FILE):
        print("\n  [Info] No password history found.")
        return

    with open(HISTORY_FILE, "r") as f:
        lines = f.readlines()

    if not lines:
        print("\n  [Info] History file is empty.")
        return

    print("\n  --- Password History ---")
    for i, line in enumerate(lines, 1):
        print(f"  {i}. {line.strip()}")
    print("  ------------------------")


def clear_history():
    """Delete all saved passwords from the history file."""
    if os.path.exists(HISTORY_FILE):
        open(HISTORY_FILE, "w").close()
        print("  [Done] History cleared.")
    else:
        print("  [Info] No history to clear.")


def ask_yes_no(prompt):
    """Ask a yes/no question and return True for 'y', False for 'n'."""
    while True:
        answer = input(prompt + " (y/n): ").strip().lower()
        if answer in ("y", "yes"):
            return True
        elif answer in ("n", "no"):
            return False
        else:
            print("  [!] Please enter 'y' or 'n'.")


def ask_int(prompt, min_val, max_val):
    """Ask the user for an integer within a specified range."""
    while True:
        try:
            value = int(input(prompt))
            if min_val <= value <= max_val:
                return value
            else:
                print(f"  [!] Please enter a number between {min_val} and {max_val}.")
        except ValueError:
            print("  [!] Invalid input. Please enter a number.")


def display_menu():
    """Print the main menu."""
    print("\n" + "=" * 40)
    print("       🔐 Password Generator")
    print("=" * 40)
    print("  1. Generate a new password")
    print("  2. View password history")
    print("  3. Clear password history")
    print("  4. Exit")
    print("=" * 40)
    print("  Choose an option: ", end="")


def generate_flow():
    """Handle the full password generation process."""
    print("\n  --- Configure your password ---")

    # Ask password length
    length = ask_int("  Length (4 - 64): ", 4, 64)

    # Ask which character types to include
    use_upper   = ask_yes_no("  Include uppercase letters? (A-Z)")
    use_lower   = ask_yes_no("  Include lowercase letters? (a-z)")
    use_digits  = ask_yes_no("  Include digits? (0-9)")
    use_symbols = ask_yes_no("  Include symbols? (!@#...)")

    # Build the character pool
    pool = get_characters(use_upper, use_lower, use_digits, use_symbols)

    # Make sure at least one option was selected
    if not pool:
        print("\n  [Error] You must select at least one character type!")
        return

    # Generate password
    password = generate_password(length, pool)
    strength = check_strength(password)

    print("\n  ✅ Generated Password: " + password)
    print(f"  📊 Strength: {strength}")

    # Ask to save
    if ask_yes_no("\n  Save this password to history?"):
        save_to_history(password)


# ========================================
#                Main Loop
# ========================================
def main():
    print("\n  Welcome to the Password Generator!")
    print("  Your passwords are generated locally and never shared.")

    while True:
        display_menu()
        choice = input().strip()

        if choice == "1":
            generate_flow()
        elif choice == "2":
            view_history()
        elif choice == "3":
            clear_history()
        elif choice == "4":
            print("\n  Goodbye! Stay secure! 🔐\n")
            break
        else:
            print("  [!] Invalid option. Please choose 1-4.")


if __name__ == "__main__":
    main()
