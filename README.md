# Bank Ledger System

## Purpose

A menu program for the clerk of a small bank. It keeps customers, accounts
and a ledger of every deposit, withdrawal and transfer, so the balances are
always right and nothing has to be worked out by hand.

It was made for the module Python Programming B100C.

## How to install and run

You need Python 3.6 or newer. No extra packages are needed.

1. Download the project:

       git clone https://github.com/Code-Smith-07/bank-ledger-system.git
       cd bank-ledger-system

2. Start it:

       python3 main.py

   On Windows use `python main.py`.

The data is saved in `bank_data.json`, which is created the first time you
add a customer. To start again from zero, delete that file and the `.bak`
file next to it.

## Example usage

The menu:

```
===== Campus Bank Ledger =====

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

Choose:
```

Add a customer and open an account:

```
Choose: 1
Name: Ravi Kumar
Phone: 9876543210
Email: ravi@example.com
Customer added. Id is C101

Choose: 4
Customer id: C101
Savings or current: savings
First deposit: €5000
Account opened for Ravi Kumar. Number is 1001
```

Deposit money, then try to take out too much:

```
Choose: 5
Account number: 1001
Amount: €1500
Done. New balance €6,500.00

Choose: 6
Account number: 1001
Amount: €9000
Error: Not enough balance. You can take out up to €6,000.00 (minimum balance €500).
```

Statement:

```
Choose: 8
Account number: 1001

Ravi Kumar  |  1001  |  savings
-------------------------------------------------------------------------------------
Id      Date              Type                   Amount         Balance  Note
-------------------------------------------------------------------------------------
T0001   30-11-2026 15:31  DEPOSIT             +5,000.00        5,000.00  Opening deposit
T0002   30-11-2026 15:31  DEPOSIT             +1,500.00        6,500.00
-------------------------------------------------------------------------------------
Balance: €6,500.00
```

Type amounts as numbers only, like `1500`. The program already shows the
euro sign.

## Key features

- Add, edit and search customers
- Savings accounts (minimum balance €500) and current accounts (€1000)
- Deposit, withdraw and transfer, with a ledger entry for each one
- Statement with the balance after every entry
- Close an account and show the payout
- Summary of the whole bank
- Wrong input shows a clear message and does not stop the program
- Saves after every change and keeps a backup of the last save

## Files

| File | What is inside |
|---|---|
| main.py | the menu, run this one |
| bank.py | `Bank`: all customers and accounts, transfers, summary |
| customer.py | `Customer`: personal details and their checks |
| account.py | `Account`: balance, money rules, ledger |
| transaction.py | `Transaction`: one line in the ledger |
| datastore.py | `DataStore`: saving and loading the JSON file |
| errors.py | the custom errors |
