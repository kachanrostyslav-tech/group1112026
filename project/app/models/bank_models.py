import uuid

from utils.string_utils import clean_name


class BankAccount:
    def __init__(self, customer_name: str):
        self.owner = clean_name(customer_name)
        self.money = 0
        self.id = str(uuid.uuid4())
        self.transactions = []


    def deposit_money(self, sum: int):
        self.money += sum
        self.transactions.append(f"deposit amount {sum}")
