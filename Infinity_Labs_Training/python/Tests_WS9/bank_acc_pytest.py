import pytest

from bank_account import BankAccount

@pytest.fixture
def acc_obj():
    tmp_acc_obj = BankAccount(0)
    tmp_acc_obj.balance = 10
    return tmp_acc_obj

def test_withdraw_neg_num(acc_obj):
    with pytest.raises(ValueError, match="Cannot withdraw negative number"):
        acc_obj.withdraw(-5)

def test_withdraw_non_int_float(acc_obj):
    with pytest.raises(TypeError):
        acc_obj.withdraw("10")
    with pytest.raises(TypeError):
        acc_obj.withdraw(True)
    with pytest.raises(TypeError):
        acc_obj.withdraw([0, 10])

def test_withdraw(acc_obj):
    assert acc_obj.withdraw(7) == True
    assert acc_obj.withdraw(5) == False
    assert acc_obj.balance == 3

def test_deposit_neg_num(acc_obj):
    with pytest.raises(ValueError, match="Cannot deposit negative number"):
        acc_obj.deposit(-5)

def test_deposit_non_int_float(acc_obj):
    with pytest.raises(TypeError):
        acc_obj.deposit("10")
    with pytest.raises(TypeError):
        acc_obj.deposit(True)
    with pytest.raises(TypeError):
        acc_obj.deposit([0, 10])


def test_deposit(acc_obj):
    assert acc_obj.deposit(10) == True
    assert acc_obj.balance == 20