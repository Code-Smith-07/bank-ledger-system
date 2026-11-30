"""Customer class."""

from errors import InvalidInputError


class Customer:
    """A person who has accounts in the bank."""

    def __init__(self, customer_id, name, phone, email, accounts=None):
        self.customer_id = customer_id
        self.accounts = accounts or []
        self.update_name(name)
        self.update_phone(phone)
        self.update_email(email)

    def update_name(self, name):
        """Set the name, only letters, spaces and dots allowed."""
        name = " ".join(name.split())
        letters = name.replace(" ", "").replace(".", "")
        if len(letters) < 2 or not letters.isalpha():
            raise InvalidInputError("Enter a proper name (letters only).")
        self.name = name.title()

    def update_phone(self, phone):
        """Set the phone number, must be 10 digits."""
        phone = phone.strip().replace(" ", "")
        if not (phone.isascii() and phone.isdigit() and len(phone) == 10):
            raise InvalidInputError("Phone number must have 10 digits.")
        self.phone = phone

    def update_email(self, email):
        """Set the email after a basic check."""
        email = email.strip().lower()
        user, _, domain = email.partition("@")
        if not user or "." not in domain or "@" in domain or " " in email:
            raise InvalidInputError("Email does not look right.")
        self.email = email

    def add_account(self, account_no):
        """Link an account number to this customer."""
        if account_no not in self.accounts:
            self.accounts.append(account_no)

    def matches(self, text):
        """Check if the search text is in the name, phone or id."""
        text = text.strip().lower()
        return (text in self.name.lower()
                or text in self.phone
                or text == self.customer_id.lower())

    def to_dict(self):
        """Convert to a dictionary for saving."""
        return {
            "customer_id": self.customer_id,
            "name": self.name,
            "phone": self.phone,
            "email": self.email,
            "accounts": self.accounts,
        }

    @classmethod
    def from_dict(cls, data):
        """Make a Customer from saved data."""
        return cls(data["customer_id"], data["name"], data["phone"],
                   data["email"], data["accounts"])
