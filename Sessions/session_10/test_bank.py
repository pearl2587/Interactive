import unittest
from bank import BankAccount


class TestBankAccount(unittest.TestCase):
    def setUp(self):
        self.my_account = BankAccount("123456789", 1000)

    def test_set_up(self):
        self.assertEqual(self.my_account.get_balance(), 1000)
        self.assertEqual(self.my_account._account_number, "123456789")

    def test_withdraw(self):
        self.my_account.transaction('withdraw', 500)
        self.assertEqual(self.my_account.get_balance(), 500)

    def test_deposit(self):
        self.my_account.transaction('deposit', 200)
        self.assertEqual(self.my_account.get_balance(), 1200)
