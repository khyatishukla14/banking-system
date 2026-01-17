class Account:
    def __init__(self, name, account_no):
        self.name = name
        self.balance = 0
        self.account_no = account_no
        print("Congratulations! New bank account created.")
        print("Pls credit an initial sum")
    def credit(self, amount):
        if amount > 0:
            self.balance += amount
            print("Rs.", amount, "was credited to your account")
            print("New balance is", self.get_balance())
        else:
            print("Invalid amount entered")  
    def debit(self, amount):
        if self.balance >= amount:
            self.balance -= amount
            print("Rs.", amount, "was debited from your account")
            print("Remaining balance is", self.get_balance())
        else:
            print("Insufficient balance")
       
    def get_balance(self):
        return self.balance

name = input("Enter account holder name: ")
account_no = int(input("Enter account number: "))
acc1 = Account(name, account_no)

initial_amount = int(input("Enter initial amount to credit: "))
acc1.credit(initial_amount)
print("Final balance: ", acc1.get_balance())