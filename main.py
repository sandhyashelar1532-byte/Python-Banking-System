
from bank import Bank

bank = Bank("Smart Banking System")


def get_amount():
    try:
        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be greater than zero!")
            return None

        return amount

    except ValueError:
        print("Please enter a valid number!")
        return None


while True:

    print("\n===== SMART BANKING SYSTEM =====")
    print("1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Check Balance")
    print("5. Transaction History")
    print("6. Display All Accounts")
    print("7. Calculate Savings Interest")
    print("8. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":

        name = input("Enter account holder name: ").strip()
        number = input("Enter account number: ").strip()
        account_type = input(
            "Enter account type (regular/savings): "
        ).lower().strip()

        if name and number:
            bank.create_account(name, number, account_type)
        else:
            print("Name and account number cannot be empty!")

    elif choice in ["2", "3", "4", "5", "7"]:

        number = input("Enter account number: ").strip()
        account = bank.find_account(number)

        if account:

            if choice == "2":
                amount = get_amount()
                if amount is not None:
                    account.deposit(amount)

            elif choice == "3":
                amount = get_amount()
                if amount is not None:
                    account.withdraw(amount)

            elif choice == "4":
                account.display_details()

            elif choice == "5":
                account.show_transactions()

            elif choice == "7":
                if hasattr(account, "calculate_interest"):
                    account.calculate_interest()
                else:
                    print("Interest is available only for savings accounts.")

    elif choice == "6":
        bank.display_all_accounts()

    elif choice == "8":
        print("Thank you for using Smart Banking System!")
        break

    else:
        print("Invalid choice! Please try again.")
