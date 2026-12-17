import logging

logger = logging.getLogger(__name__)

class BankAccount:
    def __init__(self, accountNumber: str, balance: float = 0.0):
        if balance < 0:
            raise ValueError("начальный баланс не может быть отрицательным")
        self.accountNumber = accountNumber
        self._balance = float(balance)
    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("сумма пополнения должна быть положительной")
        self._balance += amount
        logger.info("пополнение: %s", amount)
    def withdraw(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("сумма снятия должна быть положительной")
        if amount > self._balance:
            raise ValueError("Insufficient funds")
        self._balance -= amount
        logger.info("снятие: %s", amount)
    def getBalance(self) -> float:
        return self._balance
