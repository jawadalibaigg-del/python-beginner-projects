# ATM Simulator

A simple command-line ATM machine written in pure Python (standard library only).

## Features
- PIN login with 3 attempts before the card is "blocked"
- Check balance
- Deposit money
- Withdraw money (with an insufficient-balance check)
- Transaction history
- Menu that repeats until you choose Exit

## How to run
```bash
python atm_simulator.py
```
The demo PIN is **1234**. The account starts with a balance of Rs 5000.00.

## Example session
```
===== Welcome to the ATM Simulator =====
(Demo PIN is 1234)
Enter your 4-digit PIN: 1234

Welcome back, Jawad Alam!

===== ATM MENU =====
1. Check Balance
2. Deposit Money
3. Withdraw Money
4. Transaction History
5. Exit
====================
Choose an option (1-5): 2
Enter amount to deposit: Rs 1000
Rs 1000.00 deposited. New balance: Rs 6000.00
```

## What was learned
- **Dictionaries** — grouping related data (owner, PIN, balance, history) under one name
- **Lists** — keeping an ordered record of transactions
- **Functions** — one small job per function (deposit, withdraw, menu...)
- **while loops** — repeating the menu and retrying the PIN
- **if / elif / else** — choosing what to do from the menu choice
- **try / except** — handling non-number input without crashing
- **f-strings** — clean, formatted output like `Rs {amount:.2f}`
- **`if __name__ == "__main__":`** — running code only when the file is executed directly
