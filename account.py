class Account:
    def __init__(self, balance, account_no):
        self.balance = balance
        self.account_no = account_no
    def debit(self, amount):
        self.balance -= amount
        print("Rs.", amount, "was debited from your account")
        print("Remaining balance is", self.get_balance())
    def credit(self, amount):
        self.balance += amount
        print("Rs.", amount, "was credited to your account")
        print("Remaining balance is", self.get_balance())
    def get_balance(self):
        return self.balance

acc1 = Account(10000, 12345) #10000 is the balance and 12345 is the account number
print(acc1.account_no)
print(acc1.balance)
acc1.debit(1000)
acc1.credit(4000)
acc1.get_balance