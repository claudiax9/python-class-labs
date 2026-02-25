"""
Implement a simplified banking system that supports two types of accounts: regular accounts and savings accounts.
Each account must support deposits, withdrawals, transfers, and transaction history.

Requirements:

    - Create a base class BankAccount with:
        Attributes:
            owner: the name of the account holder
            balance: the current balance (default = 0)
            transactions: a list to store textual descriptions of each operation

        Methods:
            deposit(amount): increases the balance and records a transaction
            withdraw(amount): decreases the balance if sufficient funds exist
            transfer(other_account, amount): transfers money to another account, recording the operation in both accounts
            history(): displays all transactions and the current balance

    - Create a subclass SavingsAccount that extends BankAccount by adding:
            interest_rate: a float (e.g., 0.05 = 5%)
            apply_interest(): adds interest to the balance and records it as a transaction
"""

class BankAccount:
    def __init__(self, bankAccountName, balance=0):
        self.bankAccountName = bankAccountName
        self.balance = balance
        self.transactions = [] # lista in care salvez istoricul tranzactiilor
    def deposit(self, amount): # adaug bani in cont
        self.balance += amount
        self.transactions.append(f"{self.bankAccountName} deposited {amount:.2f} RON")
    def withdraw(self, amount): # retrag bani din cont
        if amount <= self.balance:
            self.balance -= amount
            self.transactions.append(f"Withdrew: {amount:.2f} RON")
        else:
            self.transactions.append(f"Insufficient balance to withdraw {amount:.2f} RON")
            return
    def transfer(self, other_account, amount):
        if amount <= self.balance:
            self.balance -= amount
            other_account.balance += amount
            self.transactions.append(f"Transfer: {amount:.2f} RON to {other_account.bankAccountName}")
            other_account.transactions.append(f"{other_account.bankAccountName} received {amount:.2f} RON from {self.bankAccountName}")
        else:
            other_account.transactions.append(f"Insufficient balance to transfer {amount:.2f} RON to {other_account.bankAccountName}")
            return
    def history(self):
        for transaction in self.transactions:
            print(transaction)
        print(f"Current balance: {self.balance:.2f} RON\n")

class SavingsAccount(BankAccount): # clasa care mosteneste BankAccoutn
    def __init__(self, bankAccountName, balance=0, interest_rate=0.05):
        super().__init__(bankAccountName, balance)
        self.interest_rate = interest_rate

    def apply_interest(self):
        interest = self.balance * self.interest_rate
        self.balance += interest
        self.transactions.append(f"Applied interest: +{interest:.2f} RON")


account1 = BankAccount("Ana", 1000)
account2 = SavingsAccount("Ana Cont economii", 5000, 0.03)
account1.deposit(500)
account1.withdraw(200)
account1.transfer(account2, 300)
account2.transfer(account1, 60000)
account2.apply_interest()
account1.history()
account2.history()