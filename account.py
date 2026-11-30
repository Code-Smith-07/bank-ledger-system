"""Account class."""

import math

from errors import (AccountClosedError, InsufficientFundsError,
                    InvalidInputError)
from transaction import Transaction


class Account:
    """A savings or current account."""

    MIN_BALANCE = {"savings": 500, "current": 1000}
    MAX_AMOUNT = 10000000

    def __init__(self, account_no, customer_id, kind, balance=0.0,
                 active=True):
        if kind not in self.MIN_BALANCE:
            raise InvalidInputError("Account type must be savings or current.")
        self.account_no = account_no
        self.customer_id = customer_id
        self.kind = kind
        self.balance = balance
        self.active = active
        self.transactions = []

    def check_active(self):
        """Stop if the account is closed."""
        if not self.active:
            raise AccountClosedError(f"Account {self.account_no} is closed.")

    def check_amount(self, amount):
        """Return the amount rounded to cents, or raise an error."""
        if not math.isfinite(amount):
            raise InvalidInputError("Amount must be a normal number.")
        amount = round(amount, 2)
        if amount <= 0:
            raise InvalidInputError("Amount must be more than zero.")
        if amount > self.MAX_AMOUNT:
            raise InvalidInputError(
                f"Limit is €{self.MAX_AMOUNT:,} at one time.")
        return amount

    def available(self):
        """Money that can be taken out without breaking the minimum."""
        return max(0, round(self.balance - self.MIN_BALANCE[self.kind], 2))

    def deposit(self, amount, kind="DEPOSIT", note=""):
        """Add money to the account."""
        self.check_active()
        amount = self.check_amount(amount)
        self.balance = round(self.balance + amount, 2)
        self.add_entry(kind, amount, note)

    def withdraw(self, amount, kind="WITHDRAW", note=""):
        """Take money out, minimum balance must stay."""
        self.check_active()
        amount = self.check_amount(amount)
        if amount > self.available():
            raise InsufficientFundsError(
                f"Not enough balance. You can take out up to "
                f"€{self.available():,.2f} "
                f"(minimum balance €{self.MIN_BALANCE[self.kind]}).")
        self.balance = round(self.balance - amount, 2)
        self.add_entry(kind, amount, note)

    def close(self):
        """Pay out what is left and close the account."""
        self.check_active()
        payout = self.balance
        self.balance = 0.0
        if payout > 0:
            self.add_entry("CLOSED", payout, "Account closed")
        self.active = False
        return payout

    def add_entry(self, kind, amount, note):
        """Write one line in the ledger."""
        txn_id = f"T{len(self.transactions) + 1:04d}"
        self.transactions.append(
            Transaction(txn_id, kind, amount, self.balance, note))

    def to_dict(self):
        """Convert to a dictionary for saving."""
        return {
            "account_no": self.account_no,
            "customer_id": self.customer_id,
            "kind": self.kind,
            "balance": self.balance,
            "active": self.active,
            "transactions": [t.to_dict() for t in self.transactions],
        }

    @classmethod
    def from_dict(cls, data):
        """Make an Account from saved data."""
        account = cls(data["account_no"], data["customer_id"], data["kind"],
                      data["balance"], data["active"])
        for item in data["transactions"]:
            account.transactions.append(Transaction.from_dict(item))
        return account
