
classDiagram
    class Account {
        <<abstract>>
        -balance
        +deposit()
        +withdraw()
        +display_details()
        +account_type()
        +show_transactions()
    }

    class SavingsAccount {
        +interest_rate
        +calculate_interest()
        +account_type()
    }

    class RegularAccount {
        +account_type()
    }

    class Transaction {
        +transaction_type
        +amount
        +date
        +display_transaction()
    }

    class Bank {
        +bank_name
        +accounts
        +create_account()
        +find_account()
        +display_all_accounts()
    }

    Account <|-- SavingsAccount
    Account <|-- RegularAccount
    Account --> Transaction
    Bank o-- Account
