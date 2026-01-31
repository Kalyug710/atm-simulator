# ATM Simulator with File Persistence

import json
import os

DATA_FILE = "atm_data.json"

class ATM:
    def __init__(self, pin="1234"):
        self.pin = pin
        self.balance = 0
        self.load_data()

    def load_data(self):
        """Load balance from file if it exists."""
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, "r") as file:
                data = json.load(file)
                self.balance = data.get("balance", 0)
        else:
            self.balance = 1000  # Default starting balance

    def save_data(self):
        """Save current balance to file."""
        with open(DATA_FILE, "w") as file:
            json.dump({"balance": self.balance}, file)

    def check_pin(self, entered_pin):
        return entered_pin == self.pin

    def check_balance(self):
        print(f"\nYour current balance is: ₹{self.balance}")

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"\n₹{amount} deposited successfully!")
            self.save_data()
        else:
            print("\nInvalid amount!")

    def withdraw(self, amount):
        if amount <= 0:
            print("\nInvalid amount!")
        elif amount > self.balance:
            print("\nInsufficient balance!")
        else:
            self.balance -= amount
            print(f"\n₹{amount} withdrawn successfully!")
            self.save_data()

def main():
    atm = ATM()
    print("Welcome to the ATM Simulator with File Persistence!")
    entered_pin = input("Enter your 4-digit PIN: ")

    if not atm.check_pin(entered_pin):
        print("Incorrect PIN! Exiting...")
        return

    while True:
        print("\nSelect an option:")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")

        choice = input("Enter choice (1-4): ")

        if choice == "1":
            atm.check_balance()
        elif choice == "2":
            try:
                amount = float(input("Enter amount to deposit: ₹"))
                atm.deposit(amount)
            except ValueError:
                print("\nPlease enter a valid number!")
        elif choice == "3":
            try:
                amount = float(input("Enter amount to withdraw: ₹"))
                atm.withdraw(amount)
            except ValueError:
                print("\nPlease enter a valid number!")
        elif choice == "4":
            print("Thank you for using the ATM Simulator. Goodbye!")
            break
        else:
            print("Invalid option. Please try again.")

if __name__ == "__main__":
    main()
