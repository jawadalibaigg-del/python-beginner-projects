"""
ATM Simulator - a simple command-line ATM machine.

The program keeps one bank account in memory (a dictionary) and lets the
user check the balance, deposit money, withdraw money and see the list of
past transactions. The menu repeats until the user chooses to exit.

Run it with:  python atm_simulator.py
"""

# The account is a dictionary: it groups all the facts about one account
# (owner, PIN, balance, history) under one name, so we can pass it around
# as a single value instead of many separate variables.
account = {
    "owner": "Jawad Alam",
    "pin": "1234",
    "balance": 5000.0,
    "transactions": [],  # a list of short text lines, newest last
}


def check_pin():
    """Ask for the PIN up to 3 times. Return True if it matches."""
    attempts = 0
    while attempts < 3:
        entered = input("Enter your 4-digit PIN: ").strip()
        if entered == account["pin"]:
            print(f"\nWelcome back, {account['owner']}!")
            return True
        attempts += 1
        print(f"Wrong PIN. {3 - attempts} attempt(s) left.")
    print("Too many wrong attempts. Card blocked. Goodbye!")
    return False


def show_balance():
    """Print the current balance with 2 decimal places."""
    print(f"\nYour current balance is: Rs {account['balance']:.2f}")


def deposit():
    """Add money to the balance and record the transaction."""
    try:
        amount = float(input("Enter amount to deposit: Rs "))
    except ValueError:
        print("Please enter a number, e.g. 500 or 250.50")
        return
    if amount <= 0:
        print("Deposit amount must be more than 0.")
        return
    account["balance"] += amount
    account["transactions"].append(f"Deposited Rs {amount:.2f}")
    print(f"Rs {amount:.2f} deposited. New balance: Rs {account['balance']:.2f}")


def withdraw():
    """Take money out if the balance is enough, and record it."""
    try:
        amount = float(input("Enter amount to withdraw: Rs "))
    except ValueError:
        print("Please enter a number, e.g. 500 or 250.50")
        return
    if amount <= 0:
        print("Withdrawal amount must be more than 0.")
        return
    if amount > account["balance"]:
        print(f"Not enough balance! You have Rs {account['balance']:.2f}.")
        return
    account["balance"] -= amount
    account["transactions"].append(f"Withdrew Rs {amount:.2f}")
    print(f"Please take your Rs {amount:.2f}. New balance: Rs {account['balance']:.2f}")


def show_transactions():
    """Print every recorded transaction, oldest first."""
    print("\n--- Transaction History ---")
    if not account["transactions"]:
        print("No transactions yet.")
        return
    for number, entry in enumerate(account["transactions"], start=1):
        print(f"{number}. {entry}")


def show_menu():
    """Print the menu once."""
    print("\n===== ATM MENU =====")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Transaction History")
    print("5. Exit")
    print("====================")


def main():
    """Run the ATM: check the PIN once, then loop the menu until exit."""
    print("===== Welcome to the ATM Simulator =====")
    print("(Demo PIN is 1234)")
    if not check_pin():
        return

    while True:
        show_menu()
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            show_balance()
        elif choice == "2":
            deposit()
        elif choice == "3":
            withdraw()
        elif choice == "4":
            show_transactions()
        elif choice == "5":
            print(f"\nThank you, {account['owner']}. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


# This guard means: run main() only when this file is executed directly,
# not when it is imported by another file.
if __name__ == "__main__":
    main()
