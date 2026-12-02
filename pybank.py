from dataclasses import dataclass, field
from datetime import datetime
from decimal import Decimal, InvalidOperation

@dataclass
class Account:
    holder: str
    account_number: str
    balance: Decimal = Decimal("0.00")
    transactions: list = field(default_factory=list)

    def record(self, kind, amount):
        self.transactions.append({
            "type": kind,
            "amount": amount,
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "balance": self.balance
        })

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")
        self.balance += amount
        self.record("Deposit", amount)

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")
        if amount > self.balance:
            raise ValueError("Insufficient balance.")
        self.balance -= amount
        self.record("Withdrawal", amount)

    def show_transactions(self):
        if not self.transactions:
            print("No transactions yet.")
            return
        print("\\nDATE                 TYPE         AMOUNT       BALANCE")
        for txn in self.transactions:
            print(f'{txn["date"]}  {txn["type"]:<11} ₹{txn["amount"]:>9.2f}  ₹{txn["balance"]:>9.2f}')

def read_amount(prompt):
    try:
        value = Decimal(input(prompt).strip())
        if not value.is_finite():
            raise ValueError
        return value.quantize(Decimal("0.01"))
    except (InvalidOperation, ValueError):
        raise ValueError("Please enter a valid numeric amount.")

def main():
    print("================================")
    print("          PYBANK SYSTEM")
    print("================================")
    holder = input("Account holder name: ").strip()
    if not holder:
        print("Name cannot be empty.")
        return
    account_number = input("Create an account number: ").strip()
    if not account_number:
        print("Account number cannot be empty.")
        return
    account = Account(holder, account_number)
    print(f"Welcome, {account.holder}! Your demo account is ready.")

    while True:
        print("\\n1. Check balance")
        print("2. Deposit money")
        print("3. Withdraw money")
        print("4. Transaction history")
        print("0. Exit")
        choice = input("Choose an option: ").strip()
        try:
            if choice == "1":
                print(f"Available balance: ₹{account.balance:.2f}")
            elif choice == "2":
                amount = read_amount("Deposit amount: ₹")
                account.deposit(amount)
                print(f"Deposit successful. Balance: ₹{account.balance:.2f}")
            elif choice == "3":
                amount = read_amount("Withdrawal amount: ₹")
                account.withdraw(amount)
                print(f"Withdrawal successful. Balance: ₹{account.balance:.2f}")
            elif choice == "4":
                account.show_transactions()
            elif choice == "0":
                print("Thank you for using PyBank. Goodbye!")
                break
            else:
                print("Invalid option. Please try again.")
        except ValueError as error:
            print(f"Error: {error}")

if __name__ == "__main__":
    main()