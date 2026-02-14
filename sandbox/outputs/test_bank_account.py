import pytest
from BankAccount import BankAccount

def test_deposit():
    account = BankAccount("John", 100)
    account.deposit(50)
    assert account.balance == 150

def test_withdraw_success():
    account = BankAccount("Jane", 200)
    result = account.withdraw(100)
    assert result == True
    assert account.balance == 100

def test_withdraw_insufficient():
    account = BankAccount("Alice", 100)
    result = account.withdraw(200)
    assert result == False
    assert account.balance == 100

def test_calculate_interest():
    assert BankAccount.calculate_interest(100, 0.05) == 5.0