class BankAccount:
    def __init__(self, owner, initial_balance):
        self.owner = owner
        self.balance = initial_balance
        self.active = True

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount

    def withdraw(self, amount):
        if amount > 0 and self.balance >= amount:
            self.balance -= amount
            return True
        return False

    def print_statement(self):
        print(f"Owner: {self.owner}")
        print(f"Balance: {self.balance}")
        print(f"Active: {self.active}")

    @staticmethod
    def calculate_interest(balance, rate):
        result = 0
        for i in range(1):
            result = balance * rate
        return result