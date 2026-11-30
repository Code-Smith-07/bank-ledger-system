"""Bank Ledger System - run this file."""

import os

from datastore import DataStore
from errors import BankError, DataFileError, InvalidInputError

BANK_NAME = "Campus Bank"
DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                         "bank_data.json")

MENU = """
 1. Add customer
 2. Edit customer
 3. Search customer
 4. Open account
 5. Deposit
 6. Withdraw
 7. Transfer
 8. Account statement
 9. Close account
10. Bank summary
 0. Exit
"""


def ask_amount(text):
    """Ask for an amount and turn it into a number."""
    value = input(text).replace(",", "").strip()
    try:
        return float(value)
    except ValueError:
        raise InvalidInputError("Please enter the amount in numbers.")


def add_customer(bank):
    """Menu option 1."""
    customer = bank.add_customer(input("Name: "), input("Phone: "),
                                 input("Email: "))
    print(f"Customer added. Id is {customer.customer_id}")


def edit_customer(bank):
    """Menu option 2."""
    customer = bank.find_customer(input("Customer id: "))
    print("Press enter to keep the old value.")
    bank.update_customer(customer.customer_id,
                         input(f"Name ({customer.name}): ").strip(),
                         input(f"Phone ({customer.phone}): ").strip(),
                         input(f"Email ({customer.email}): ").strip())
    print("Details updated.")


def search_customer(bank):
    """Menu option 3."""
    found = bank.search_customers(input("Name, phone or id: "))
    if not found:
        print("Nobody found.")
    for customer in found:
        print(f"\n{customer.customer_id}  {customer.name}  "
              f"{customer.phone}  {customer.email}")
        for number in customer.accounts:
            account = bank.find_account(number)
            status = "active" if account.active else "closed"
            print(f"   {number}  {account.kind:<8} "
                  f"€{account.balance:,.2f}  ({status})")


def open_account(bank):
    """Menu option 4."""
    customer = bank.find_customer(input("Customer id: "))
    kind = input("Savings or current: ").strip().lower()
    amount = ask_amount("First deposit: €")
    account = bank.open_account(customer.customer_id, kind, amount)
    print(f"Account opened for {customer.name}. "
          f"Number is {account.account_no}")


def deposit(bank):
    """Menu option 5."""
    account = bank.find_account(input("Account number: "))
    account.deposit(ask_amount("Amount: €"))
    print(f"Done. New balance €{account.balance:,.2f}")


def withdraw(bank):
    """Menu option 6."""
    account = bank.find_account(input("Account number: "))
    account.withdraw(ask_amount("Amount: €"))
    print(f"Done. New balance €{account.balance:,.2f}")


def transfer(bank):
    """Menu option 7."""
    from_no = input("From account: ")
    to_no = input("To account: ")
    bank.transfer(from_no, to_no, ask_amount("Amount: €"))
    print("Transfer done.")


def show_statement(bank):
    """Menu option 8."""
    account = bank.find_account(input("Account number: "))
    customer = bank.find_customer(account.customer_id)
    print(f"\n{customer.name}  |  {account.account_no}  |  {account.kind}")
    print("-" * 85)
    print(f"{'Id':<8}{'Date':<18}{'Type':<14}{'Amount':>15}"
          f"{'Balance':>16}  Note")
    print("-" * 85)
    for txn in account.transactions:
        print(txn.as_row())
    print("-" * 85)
    print(f"Balance: €{account.balance:,.2f}")


def close_account(bank):
    """Menu option 9."""
    account = bank.find_account(input("Account number: "))
    account.check_active()
    sure = input(f"Close account {account.account_no}? (y/n): ")
    if sure.strip().lower() == "y":
        payout = account.close()
        print(f"Account closed. Pay €{payout:,.2f} to the customer.")
    else:
        print("Not closed.")


def show_summary(bank):
    """Menu option 10."""
    print()
    for label, value in bank.summary().items():
        print(f"{label:<18}: {value}")


ACTIONS = {
    "1": add_customer,
    "2": edit_customer,
    "3": search_customer,
    "4": open_account,
    "5": deposit,
    "6": withdraw,
    "7": transfer,
    "8": show_statement,
    "9": close_account,
    "10": show_summary,
}

# these only show data, no need to save after them
VIEW_ONLY = ("3", "8", "10")


def load_bank(store):
    """Load the saved bank, try the backup if the file is damaged."""
    try:
        return store.load(BANK_NAME)
    except DataFileError as err:
        print("Error:", err)
        answer = input("Try the backup file? (y/n): ").strip().lower()
        if answer == "y" and store.restore_backup():
            return store.load(BANK_NAME)
        raise


def run_menu(bank, store):
    """Show the menu until the user exits."""
    while True:
        print(f"\n===== {bank.name} Ledger =====")
        print(MENU)
        choice = input("Choose: ").strip()
        if choice == "0":
            break
        if choice not in ACTIONS:
            print("Wrong choice, try again.")
            continue
        try:
            ACTIONS[choice](bank)
            if choice not in VIEW_ONLY:
                store.save(bank)
        except BankError as err:
            print("Error:", err)


def main():
    """Start the program."""
    store = DataStore(DATA_FILE)
    try:
        bank = load_bank(store)
        run_menu(bank, store)
    except DataFileError as err:
        print("Could not start:", err)
    except (KeyboardInterrupt, EOFError):
        print()
    print("Bye!")


if __name__ == "__main__":
    main()
