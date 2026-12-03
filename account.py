
from abc import ABC, abstractmethod
from transaction import Transaction


class Account(ABC):

    def __init__(self, account_holder, account_number, balance=0):
        self.account_holder = account_holder
        self.account_number = account_number
        self.__balance = balance
        self.transactions = []

    @property
    def balance(self):
        return self.__balance

    @abstractmethod
    def account_type(self):
        pass

    def display_details(self):
        print("\n--- Account Details ---")
        print("Holder:", self.account_holder)
        print("Account Number:", self.account_number)
        print("Account Type:", self.account_type())
        print("Balance: ₹", self.__balance)

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.transactions.append(Transaction("Deposit", amount))
            print("Deposit successful!")
        else:
            print("Invalid amount!")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            self.transactions.append(Transaction("Withdrawal", amount))
            print("Withdrawal successful!")
        else:
            print("Insufficient balance or invalid amount!")

    def show_transactions(self):
        print("\n--- Transaction History ---")

        if not self.transactions:
            print("No transactions yet.")

        for transaction in self.transactions:
            transaction.display_transaction()
