class BankAccount:
    bank_name = "Default Bank"

    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f'{amount} deposited. New balance is {self.balance}.')



    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f'{amount} withdrawn. New balance is {self.balance}.')
        else:
            print('Insufficient funds')

    @classmethod
    def change_bank_name(cls, new_name):
        cls.bank_name = new_name
        print(f'Bank name changed to {cls.bank_name}')

    @staticmethod
    def bank_rules():
        print("🏦 Bank Rules:")
        print("1. Minimum balance = 1000")
        print("2. Daily withdrawal limit = 50,000")
        print("3. No hidden charges 😃")

acc1 = BankAccount("Aryan", 1000000000000)
acc2 = BankAccount("Bob", 3000)
acc1.withdraw(5000)
acc2.deposit(2000)
BankAccount.change_bank_name("New Bank")
BankAccount.bank_rules()
