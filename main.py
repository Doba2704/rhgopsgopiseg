class BankAccount:
    def __init__(self, account_number, balance):
        self.account_number = account_number
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"Поповнено на {amount}. Поточний баланс: {self.balance}")

    def withdraw(self, amount):
        if self.balance >= amount:
            self.balance -= amount
            print(f"Знято {amount}. Поточний баланс: {self.balance}")
        else:
            print(f"Відмова: Недостатньо коштів для зняття {amount}!")

account = BankAccount("UA12345", 1000)
print(f"Рахунок відкрито. Початковий баланс: {account.balance}")
print("-" * 30)

account.deposit(500)
account.withdraw(200)
account.withdraw(2000)