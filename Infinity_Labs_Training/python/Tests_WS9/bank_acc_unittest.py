from bank_account import BankAccount
import unittest



class TestBankAcc(unittest.TestCase):

    def setUp(self):
        self.acc_obj = BankAccount(0)
        self.acc_obj.balance = 10

    def test_withdraw_neg_num(self):
        self.assertRaises(ValueError, self.acc_obj.withdraw, -5)

    def test_withdraw_non_int_float(self):
        self.assertRaises(TypeError, self.acc_obj.withdraw, "10")
        self.assertRaises(TypeError, self.acc_obj.withdraw, True)
        self.assertRaises(TypeError, self.acc_obj.withdraw, [0, 5])

    def test_withdraw(self):
        self.assertEqual(True, self.acc_obj.withdraw(7))
        self.assertEqual(False, self.acc_obj.withdraw(5))
        self.assertEqual(3, self.acc_obj.balance, f"Expected object balance = 3, Actual = {self.acc_obj.balance}")

    def test_deposit_neg_num(self):
        self.assertRaises(ValueError, self.acc_obj.deposit, -5)

    def test_deposit_non_int_float(self):
        self.assertRaises(TypeError, self.acc_obj.deposit, "10")
        self.assertRaises(TypeError, self.acc_obj.deposit, True)
        self.assertRaises(TypeError, self.acc_obj.deposit, [0, 5])

    def test_deposit(self):
        self.assertEqual(True, self.acc_obj.deposit(10))
        self.assertEqual(20, self.acc_obj.balance)


if __name__ == '__main__':
    unittest.main()