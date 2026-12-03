
from account import Account


class RegularAccount(Account):

    def account_type(self):
        return "Regular Account"

    def display_details(self):
        super().display_details()
        print("Account Category: Regular")
