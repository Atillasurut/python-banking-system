"""
===============================================================================
Banking System in Python
===============================================================================

Author      : Atilla Srood
Created     : 2026-03-27
Description : A console-based banking system simulation that allows users to
              create accounts, login, deposit, withdraw, transfer funds,
              apply monthly fees, add interest, and track transaction history.

Features    :
    - Account creation with unique account numbers
    - Password-protected login
    - Deposit, withdraw, and transfer operations
    - Transaction history with timestamps
    - Multiple currency support (USD, EURO, TL) with conversion
    - Monthly fees and interest rates
    - Data persistence using pickle

Usage       :
    1. Run the program: python bank.py
    2. Follow the prompts to create accounts or login
    3. Perform banking operations via the account menu

Note        :
    - Data is stored in 'accounts.pkl' locally
    - Passwords are stored in plain text (demo purpose only)
    - Pickle should not be used with untrusted data in production

===============================================================================
"""


from datetime import datetime
import pickle

def save_accounts(accounts, filename="accounts.pkl"):
    with open(filename, "wb") as f:
        pickle.dump(accounts, f)

def load_accounts(filename="accounts.pkl"):
    try:
        with open(filename, "rb") as f:
            accounts = pickle.load(f)
        if accounts:
            Bank.account_number = max(acc.account_number for acc in accounts) + 1
        return accounts
    except FileNotFoundError:
        return []

conversion_rates = {
    ("USD", "EURO"): 0.93,
    ("EURO", "USD"): 1.08,
    ("USD", "TL"): 34.0,
    ("TL", "USD"): 0.029,
    ("EURO", "TL"): 37.0,
    ("TL", "EURO"): 0.027
}

class Bank:
    account_number = 1

    def __init__(self, owner, password, currency, balance=0):
        self.owner = owner
        self.password = password
        self.balance = balance
        self.currency = currency
        self.history = []
        self.account_number = Bank.account_number
        Bank.account_number += 1

    def __str__(self):
        return f"{self.account_number} | {self.owner} | {self.balance}{self.currency}"

    def add_interest(self, rate):
        if rate < 0:
            print("Rate can't be negative!")
            return
        interest = (self.balance * rate) / 100
        self.balance += interest
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"Added {rate}% interest. New balance: {self.balance}{self.currency}")
        self.history.append({"timestamp": now, "action": "interest", "amount": interest})

    def withdraw(self, amount, password):
        if amount <= 0:
            print("Withdraw amount must be positive!")
            return
        if password != self.password:
            print("Incorrect password! Access denied")
            return
        if self.balance >= amount:
            self.balance -= amount
            now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            print(f"You withdrew {amount}{self.currency}. {self.balance}{self.currency} remaining")
            self.history.append({"timestamp": now, "action": "withdraw", "amount": amount})
        else:
            print("Insufficient funds")

    def deposit(self, amount, password):
        if amount <= 0:
            print("Deposit amount must be positive!")
            return
        if password != self.password:
            print("Incorrect password! Access denied")
            return
        self.balance += amount
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"You deposited {amount}{self.currency}. {self.balance}{self.currency} remaining")
        self.history.append({"timestamp": now, "action": "deposit", "amount": amount})

    def transfer(self, other_account, amount, password):
        if amount <= 0:
            print("Transfer amount must be positive!")
            return
        if self == other_account:
            print("You can't send balance to your own account")
            return
        if password != self.password:
            print("Incorrect password! Access denied")
            return

        if self.currency != other_account.currency:
            key = (self.currency, other_account.currency)
            if key in conversion_rates:
                converted_amount = amount * conversion_rates[key]
            else:
                print(f"No conversion rate from {self.currency} to {other_account.currency}!")
                return
        else:
            converted_amount = amount

        if self.balance >= amount:
            self.balance -= amount
            other_account.balance += converted_amount
            now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            print(f"Transferred {amount}{self.currency} from {self.owner} to {other_account.owner}")
            print(f"{self.owner} has {self.balance}{self.currency} remaining")
            print(f"{other_account.owner} has {other_account.balance}{other_account.currency} remaining")

            
            self.history.append({"timestamp": now, "action": "transfer", "amount": amount, "to": other_account.owner})
            other_account.history.append({"timestamp": now, "action": "transfer", "amount": converted_amount, "from": self.owner})
        else:
            print("Insufficient funds")

    def apply_monthly_fee(self, fee):
        if fee <= 0:
            print("Fee must be positive!")
            return
        if fee > self.balance:
            print("Fee can't be greater than balance")
            return
        self.balance -= fee
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"Monthly fee of {fee}{self.currency} applied. New balance: {self.balance}{self.currency}")
        self.history.append({"timestamp": now, "action": "fee", "amount": fee})

    def show_balance(self):
        print(f"{self.owner} has {self.balance}{self.currency}")
        print(f"{self.owner}'s Account number is {self.account_number}")

    def show_history(self):
        for item in self.history:
            line = f"{item['timestamp']} - {item['action']} {item['amount']}{self.currency}"
            if "to" in item:
                line += f" to {item['to']}"
            if "from" in item:
                line += f" from {item['from']}"
            print(line)



accounts = load_accounts()
if not accounts:
    accounts = [Bank("Atilla", "12345", "USD", 500), Bank("Srood", "67890", "EURO", 1000)]

while True:
    print("\n--- MAIN MENU ---")
    print("1) Login")
    print("2) Create Account")
    print("0) Exit")
    main_choice = input("Choose an option: ")

    if main_choice == "1":
        try:
            chosen = int(input("Enter account number: "))
        except ValueError:
            print("Please enter a valid number!")
            continue

        selected_account = next((acc for acc in accounts if acc.account_number == chosen), None)
        if not selected_account:
            print("Account not found")
            continue

        while True:
            pwd = input("Enter account password: ")
            if pwd == selected_account.password:
                print(f"Welcome, {selected_account.owner}!")
                break
            else:
                print("Incorrect password. Try again.")

    elif main_choice == "2":
        allowed_currencies = ["USD", "EURO", "TL"]
        name = input("Enter the Owner's name: ")
        password = input("Enter your password: ")

        while True:
            currency = input("Enter your currency (USD/EURO/TL): ").upper()
            if currency in allowed_currencies:
                break
            else:
                print("Invalid currency! Try again.")

        while True:
            try:
                balance = float(input("Enter your balance: "))
                if balance < 0:
                    print("Balance cannot be negative!")
                else:
                    break
            except ValueError:
                print("Please enter a valid number!")

        new_account = Bank(name, password, currency, balance)
        accounts.append(new_account)
        save_accounts(accounts)
        print(f"Account created successfully! Your account number is {new_account.account_number}")
        continue

    elif main_choice == "0":
        print("Exiting")
        break
    else:
        print("Invalid option")
        continue

   
    while True:
        print("\n--- ACCOUNT MENU ---")
        print("1) Deposit")
        print("2) Withdraw")
        print("3) Transfer")
        print("4) Show Balance")
        print("5) Show History")
        print("6) Add Interest")
        print("7) Apply Monthly Fee")
        print("0) Logout")

        choice = input("Choose an option: ")

        if choice == "1":
            try:
                amt = float(input("Enter deposit amount: "))
                selected_account.deposit(amt, pwd)
                save_accounts(accounts)
            except ValueError:
                print("Please enter a valid number!")
        elif choice == "2":
            try:
                amt = float(input("Enter withdraw amount: "))
                selected_account.withdraw(amt, pwd)
                save_accounts(accounts)
            except ValueError:
                print("Please enter a valid number!")
        elif choice == "3":
            try:
                amt = float(input("Enter transfer amount: "))
                print("Available accounts to transfer to:")
                for acc in accounts:
                    if acc != selected_account:
                        print(acc)
                to_acc_num = int(input("Enter account number to transfer to: "))
                to_account = next((acc for acc in accounts if acc.account_number == to_acc_num), None)
                if to_account:
                    selected_account.transfer(to_account, amt, pwd)
                    save_accounts(accounts)
                else:
                    print("Target account not found!")
            except ValueError:
                print("Please enter a valid number!")
        elif choice == "4":
            selected_account.show_balance()
        elif choice == "5":
            selected_account.show_history()
        elif choice == "6":
            try:
                rate = float(input("Enter interest rate (%): "))
                selected_account.add_interest(rate)
                save_accounts(accounts)
            except ValueError:
                print("Please enter a valid number!")
        elif choice == "7":
            try:
                fee = float(input("Enter monthly fee amount: "))
                selected_account.apply_monthly_fee(fee)
                save_accounts(accounts)
            except ValueError:
                print("Please enter a valid number!")
        elif choice == "0":
            print("Logging out...")
            break
        else:
            print("Invalid option!")