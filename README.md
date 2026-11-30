# Bank Ledger System

A small menu program for a bank clerk. It keeps customers, accounts and
a ledger of every deposit, withdrawal and transfer.

Run it with:

    python3 main.py

No extra packages needed. Data is saved in `bank_data.json`, and the copy
before the last save is in `bank_data.json.bak`.

| File | What is inside |
|---|---|
| main.py | menu |
| bank.py | Bank |
| customer.py | Customer |
| account.py | Account |
| transaction.py | Transaction |
| datastore.py | DataStore (JSON file) |
| errors.py | custom errors |

Minimum balance: savings €500, current €1000.
