"""Password Generator - a beginner Python project.

Generates strong random passwords using Python's `secrets` module
(cryptographically secure randomness, better than `random` for passwords).

Features:
- Choose password length
- Choose how many passwords to generate
- Toggle symbols / numbers / uppercase on or off
- Strength check for any password you type in
"""

import secrets
import string


def generate_password(length=12, use_upper=True, use_digits=True, use_symbols=True):
    """Generate one random password with the selected character sets."""
    chars = string.ascii_lowercase
    if use_upper:
        chars += string.ascii_uppercase
    if use_digits:
        chars += string.digits
    if use_symbols:
        chars += "!@#$%^&*()-_=+"

    if length < 4:
        raise ValueError("Password length should be at least 4.")

    # Guarantee at least one character from each selected set.
    password = [secrets.choice(string.ascii_lowercase)]
    if use_upper:
        password.append(secrets.choice(string.ascii_uppercase))
    if use_digits:
        password.append(secrets.choice(string.digits))
    if use_symbols:
        password.append(secrets.choice("!@#$%^&*()-_=+"))

    while len(password) < length:
        password.append(secrets.choice(chars))

    # Shuffle securely so the guaranteed characters are not predictable.
    secrets.SystemRandom().shuffle(password)
    return "".join(password)


def check_strength(password):
    """Give a simple strength rating for a password."""
    score = 0
    if len(password) >= 8:
        score += 1
    if len(password) >= 12:
        score += 1
    if any(c.islower() for c in password) and any(c.isupper() for c in password):
        score += 1
    if any(c.isdigit() for c in password):
        score += 1
    if any(c in "!@#$%^&*()-_=+" for c in password):
        score += 1

    labels = {0: "Very weak", 1: "Weak", 2: "Okay", 3: "Good", 4: "Strong", 5: "Excellent"}
    return labels[score]


def ask_yes_no(question):
    answer = input(question + " (y/n): ").strip().lower()
    return answer != "n"


def main():
    print("=" * 42)
    print("        PASSWORD GENERATOR")
    print("=" * 42)

    while True:
        print("\n1. Generate passwords")
        print("2. Check password strength")
        print("3. Exit")
        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            try:
                length = int(input("Password length (e.g. 12): "))
                count = int(input("How many passwords? (e.g. 5): "))
            except ValueError:
                print("Please enter numbers only.")
                continue

            use_upper = ask_yes_no("Include UPPERCASE letters?")
            use_digits = ask_yes_no("Include numbers?")
            use_symbols = ask_yes_no("Include symbols (!@#$...)?")

            print("\nYour passwords:")
            for _ in range(count):
                pw = generate_password(length, use_upper, use_digits, use_symbols)
                print(f"  {pw}   ({check_strength(pw)})")

        elif choice == "2":
            pw = input("Type the password to check: ")
            print(f"Strength: {check_strength(pw)}")

        elif choice == "3":
            print("Goodbye! Stay safe online.")
            break

        else:
            print("Invalid choice, please pick 1, 2 or 3.")


if __name__ == "__main__":
    main()
