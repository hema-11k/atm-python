class Account:
    def __init__(self, balance, account_no):
        self.account_no = account_no
        self.balance = balance

    def display(self):
        print("Account No:", self.account_no)
        print("Balance:", self.balance)

    def deposit(self, amount):
        self.balance += amount
        print("Amount deposited")

class SavingAccount(Account):
    def add_interest(self):
        interest = 5
        self.balance += self.balance * interest / 100
        print("Savings balance is:", self.balance)

class CurrentAccount(Account):
    def withdraw(self, w_amount):
        if w_amount <= self.balance:
            self.balance -= w_amount
            print("Amount withdrawn")
        else:
            print("Insufficient balance")



a = SavingAccount(1000, 101)
b = CurrentAccount(2000, 102)

a.deposit(100)
a.add_interest()
a.display()

b.withdraw(500)
b.display()