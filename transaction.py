"""Transaction class."""

from datetime import datetime


class Transaction:
    """One entry in the ledger."""

    CREDIT_TYPES = ("DEPOSIT", "TRANSFER IN")

    def __init__(self, txn_id, kind, amount, balance, note="", date=None):
        self.txn_id = txn_id
        self.kind = kind
        self.amount = amount
        self.balance = balance
        self.note = note
        self.date = date or datetime.now().strftime("%d-%m-%Y %H:%M")

    def is_credit(self):
        """True if money came in."""
        return self.kind in self.CREDIT_TYPES

    def signed_amount(self):
        """Amount with + or - sign for the statement."""
        if self.is_credit():
            return f"+{self.amount:,.2f}"
        return f"-{self.amount:,.2f}"

    def as_row(self):
        """One line of the statement."""
        return (f"{self.txn_id:<8}{self.date:<18}{self.kind:<14}"
                f"{self.signed_amount():>15}{self.balance:>16,.2f}"
                f"  {self.note}")

    def to_dict(self):
        """Convert to a dictionary for saving."""
        return {
            "txn_id": self.txn_id,
            "kind": self.kind,
            "amount": self.amount,
            "balance": self.balance,
            "note": self.note,
            "date": self.date,
        }

    @classmethod
    def from_dict(cls, data):
        """Make a Transaction from saved data."""
        return cls(data["txn_id"], data["kind"], data["amount"],
                   data["balance"], data["note"], data["date"])
