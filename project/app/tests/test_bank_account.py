from models.bank_models import BankAccount


class TestCreateBankAccount:
    def test_create_account(self):
        account = BankAccount("Boris")
        assert account.money == 0
        assert account.owner == "Boris"
        assert account.id
        assert not account.transactions

    def test_create_account2(self):
        account = BankAccount("Boris2")
        assert account.money == 0
        assert account.owner == "Boris2"
        assert account.id
        assert not account.transactions

class TestDepositMoney:
    def test_deposit_positive_sum(self):
        account = BankAccount("Boris")
        account.deposit_money(200)
        account.deposit_money(300)
        print(account.__dict__)
        assert account.money == 500
        assert len(account.transactions) == 2
