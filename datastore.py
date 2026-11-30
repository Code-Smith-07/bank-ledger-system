"""DataStore class, reads and writes the JSON file."""

import json
import os
import shutil

from bank import Bank
from errors import BankError, DataFileError


class DataStore:
    """Saves the bank in a JSON file."""

    def __init__(self, path):
        self.path = path
        self.backup_path = path + ".bak"

    def exists(self):
        """Check if there is a saved file."""
        return os.path.exists(self.path)

    def load(self, bank_name):
        """Load the bank, or start a new one if there is no file."""
        if not self.exists():
            return Bank(bank_name)
        try:
            with open(self.path, "r", encoding="utf-8") as file:
                return Bank.from_dict(json.load(file))
        except OSError as err:
            raise DataFileError(f"Could not open {self.path}: {err}")
        except (ValueError, KeyError, TypeError, AttributeError, BankError):
            raise DataFileError(f"{self.path} is damaged.")

    def save(self, bank):
        """Write the bank to the file."""
        temp = self.path + ".tmp"
        try:
            with open(temp, "w", encoding="utf-8") as file:
                json.dump(bank.to_dict(), file, indent=4)
            self.make_backup()
            os.replace(temp, self.path)
        except OSError as err:
            raise DataFileError(f"Could not save: {err}")

    def make_backup(self):
        """Keep a copy of the last saved file."""
        if self.exists():
            shutil.copy(self.path, self.backup_path)

    def restore_backup(self):
        """Put the backup file back, returns False if there is none."""
        if not os.path.exists(self.backup_path):
            return False
        shutil.copy(self.backup_path, self.path)
        return True
