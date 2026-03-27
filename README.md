# Python Banking System

A **console-based banking system simulation** built in Python. This project allows users to create accounts, log in, deposit, withdraw, transfer funds, apply monthly fees, add interest, and track transaction history with multiple currencies.

---

## Features

- Account creation with unique account numbers
- Password-protected login
- Deposit, withdraw, and transfer operations
- Transaction history with timestamps
- Support for multiple currencies (USD, EURO, TL) with conversion
- Monthly fees and interest rate application
- Data persistence using Python's `pickle` module

---

## Installation & Setup

1. Make sure you have Python installed (Python 3.7+ recommended)
2. Clone this repository:

```bash
git clone https://github.com/YOUR_USERNAME/python-banking-system.git
```

3. Navigate to the project folder:

```bash
cd python-banking-system
```

4. Run the program:

```bash
python bank.py
```

> **Note:** The program automatically creates a file `accounts.pkl` to store user accounts. Do **not** delete it unless you want to reset all accounts.

---

## Usage

1. When you run `bank.py`, you'll see the **Main Menu**:

```
--- MAIN MENU ---
1) Login
2) Create Account
0) Exit
```

2. **Login:** Enter your account number and password to access your account.
3. **Create Account:** Enter your name, password, currency (USD/EURO/TL), and initial balance.
4. **Account Menu:** Once logged in, you can:

```
--- ACCOUNT MENU ---
1) Deposit
2) Withdraw
3) Transfer
4) Show Balance
5) Show History
6) Add Interest
7) Apply Monthly Fee
0) Logout
```

- Deposits, withdrawals, and transfers require your password.
- Transaction history records all actions with timestamps.
- Transfers between different currencies automatically convert using preset rates.

---

## Notes

- Passwords are stored in **plain text** (for demonstration purposes only).
- `pickle` should **not** be used with untrusted data in production.
- The `accounts.pkl` file stores all account data locally; no database is required.
- If the program is restarted, all existing accounts will still be available via `accounts.pkl`.

---

## Author

**Atilla Srood**  
Created: 27-03-2026

