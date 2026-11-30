"""Custom errors for the bank ledger."""


class BankError(Exception):
    """Base class, so the menu can catch every bank error in one place."""


class InvalidInputError(BankError):
    """Raised when a name, phone, amount etc. is not valid."""


class NotFoundError(BankError):
    """Raised when a customer or account does not exist."""


class InsufficientFundsError(BankError):
    """Raised when there is not enough money to withdraw."""


class AccountClosedError(BankError):
    """Raised when someone tries to use a closed account."""


class DataFileError(BankError):
    """Raised when the JSON file cannot be read or saved."""
