
from savings_account import SavingsAccount
from regular_account import RegularAccount


class Bank:

    def __init__(self, bank_name):
        self.bank_name = bank_name
        self.accounts = []

    def create_account(self, name, account_number, account_type="regular"):

        if self.find_existing_account(account_number):
            print("Account number already exists!")
            return

        if account_type == "savings":
            account = SavingsAccount(name, account_number)

        elif account_type == "regular":
            account = RegularAccount(name, account_number)

        else:
            print("Invalid account type!")
            return

        self.accounts.append(account)
        print("Account created successfully!")

    def find_existing_account(self, account_number):
        for account in self.accounts:
            if account.account_number == account_number:
                return True
        return False

    def find_account(self, account_number):
        for account in self.accounts:
            if account.account_number == account_number:
                return account

        print("Account not found!")
        return None

    def display_all_accounts(self):
        print("\n--- All Bank Accounts ---")

        for account in self.accounts:
            account.display_details()
