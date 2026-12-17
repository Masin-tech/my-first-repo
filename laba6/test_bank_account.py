import unittest

from unittest.mock import patch
if __package__:
    from . import bank_account
else:
    import bank_account
BankAccount = bank_account.BankAccount

class TestBankAccount(unittest.TestCase):
    def setUp(self):
        self.account = BankAccount("123", 100.0)
        log = patch.object(bank_account, "logger")
        self.logger = log.start()
        self.addCleanup(log.stop)
    def test_default_balance(self):
        account = BankAccount("456")
        self.assertEqual(account.getBalance(), 0.0)
    def test_initial_balance(self):
        self.assertEqual(self.account.accountNumber, "123")
        self.assertEqual(self.account.getBalance(), 100.0)
    def test_negative_balance(self):
        with self.assertRaises(ValueError):
            BankAccount("456", -1)
    def test_deposit(self):
        self.account.deposit(25.5)
        self.assertEqual(self.account.getBalance(), 125.5)
        self.logger.info.assert_called_once_with("пополнение: %s", 25.5)
    def test_invalid_deposit(self):
        for amount in (0, -10):
            with self.subTest(amount=amount):
                with self.assertRaises(ValueError):
                    self.account.deposit(amount)
                self.assertEqual(self.account.getBalance(), 100.0)
                self.logger.info.assert_not_called()
    def test_withdraw(self):
        self.account.withdraw(30)
        self.assertEqual(self.account.getBalance(), 70.0)
        self.logger.info.assert_called_once_with("снятие: %s", 30)
    def test_withdraw_all(self):
        self.account.withdraw(100)
        self.assertEqual(self.account.getBalance(), 0.0)
    def test_insufficient_funds(self):
        with self.assertRaises(ValueError) as error:
            self.account.withdraw(101)
        self.assertEqual(str(error.exception), "Insufficient funds")
        self.assertEqual(self.account.getBalance(), 100.0)
        self.logger.info.assert_not_called()
    def test_invalid_withdraw(self):
        for amount in (0, -10):
            with self.subTest(amount=amount):
                with self.assertRaises(ValueError):
                    self.account.withdraw(amount)
                self.assertEqual(self.account.getBalance(), 100.0)
                self.logger.info.assert_not_called()
    def test_multiple_operations(self):
        self.account.deposit(50)
        self.account.withdraw(20)
        self.account.withdraw(5)
        self.assertEqual(self.account.getBalance(), 125.0)

if __name__ == "__main__":
    unittest.main()
