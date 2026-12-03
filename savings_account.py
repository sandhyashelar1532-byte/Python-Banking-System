
from account import Account


class SavingsAccount(Account):

    def __init__(self, account_holder, account_number, balance=0, interest_rate=4):
        super().__init__(account_holder, account_number, balance)
        self.interest_rate = interest_rate

    def account_type(self):
        return "Savings Account"

    def calculate_interest(self):
        interest = self.balance * self.interest_rate / 100
        print("Annual Interest: ₹", interest)
        return interest

    def display_details(self):
        super().display_details()
        print("Interest Rate:", self.interest_rate, "%")
