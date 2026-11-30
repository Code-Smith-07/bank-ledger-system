"""Bank class, keeps all customers and accounts together."""

from account import Account
from customer import Customer
from errors import InvalidInputError, NotFoundError


class Bank:
    """The main bank."""

    def __init__(self, name):
        self.name = name
        self.customers = {}
        self.accounts = {}

    def add_customer(self, name, phone, email):
        """Register a new customer."""
        customer_id = f"C{len(self.customers) + 101}"
        customer = Customer(customer_id, name, phone, email)
        for old in self.customers.values():
            if old.phone == customer.phone:
                raise InvalidInputError(
                    f"Phone already used by {old.name} ({old.customer_id}).")
        self.customers[customer_id] = customer
        return customer

    def update_customer(self, customer_id, name, phone, email):
        """Change customer details, empty values are left as they are."""
        old = self.find_customer(customer_id)
        new = Customer(old.customer_id, name or old.name, phone or old.phone,
                       email or old.email, old.accounts)
        for other in self.customers.values():
            if other is not old and other.phone == new.phone:
                raise InvalidInputError(
                    f"Phone already used by {other.name}.")
        self.customers[old.customer_id] = new
        return new

    def find_customer(self, customer_id):
        """Get a customer by id."""
        customer = self.customers.get(customer_id.strip().upper())
        if customer is None:
            raise NotFoundError("No customer with that id.")
        return customer

    def search_customers(self, text):
        """Find customers by name, phone or id."""
        return [c for c in self.customers.values() if c.matches(text)]

    def open_account(self, customer_id, kind, amount):
        """Open an account with a first deposit."""
        customer = self.find_customer(customer_id)
        account_no = str(len(self.accounts) + 1001)
        account = Account(account_no, customer.customer_id, kind)
        minimum = Account.MIN_BALANCE[kind]
        if amount < minimum:
            raise InvalidInputError(
                f"First deposit must be at least €{minimum}.")
        account.deposit(amount, note="Opening deposit")
        self.accounts[account_no] = account
        customer.add_account(account_no)
        return account

    def find_account(self, account_no):
        """Get an account by number."""
        account = self.accounts.get(account_no.strip())
        if account is None:
            raise NotFoundError("No account with that number.")
        return account

    def transfer(self, from_no, to_no, amount):
        """Move money between two accounts."""
        sender = self.find_account(from_no)
        receiver = self.find_account(to_no)
        if sender is receiver:
            raise InvalidInputError("Both accounts are the same.")
        # check receiver first so money is not lost halfway
        receiver.check_active()
        sender.withdraw(amount, "TRANSFER OUT", f"To {receiver.account_no}")
        receiver.deposit(amount, "TRANSFER IN", f"From {sender.account_no}")

    def summary(self):
        """Totals for the whole bank."""
        active = [a for a in self.accounts.values() if a.active]
        total = sum(a.balance for a in active)
        entries = sum(len(a.transactions) for a in self.accounts.values())
        return {
            "Customers": len(self.customers),
            "Active accounts": len(active),
            "Closed accounts": len(self.accounts) - len(active),
            "Ledger entries": entries,
            "Total money": f"€{total:,.2f}",
        }

    def to_dict(self):
        """Convert everything to a dictionary for saving."""
        return {
            "name": self.name,
            "customers": [c.to_dict() for c in self.customers.values()],
            "accounts": [a.to_dict() for a in self.accounts.values()],
        }

    @classmethod
    def from_dict(cls, data):
        """Make the Bank from saved data."""
        bank = cls(data["name"])
        for item in data["customers"]:
            bank.customers[item["customer_id"]] = Customer.from_dict(item)
        for item in data["accounts"]:
            bank.accounts[item["account_no"]] = Account.from_dict(item)
        return bank
