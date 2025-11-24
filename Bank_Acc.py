class BankAccount:
    def __init__(self, account_number, balance):
        self.__account_number = account_number   # private variable
        self.__balance = balance                 # private variable

    # getter method (to read balance)
    def get_balance(self):
        return self.__balance

    # setter method (to update balance safely)
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited {amount}, New Balance: {self.__balance}")
        else:
            print("Invalid deposit amount!")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print(f"Withdrew {amount}, Remaining Balance: {self.__balance}")
        else:
            print("Invalid withdrawal!")

x=BankAccount("xx123",2000)
print(x.get_balance())
x.deposit(500)
x.withdraw(2000)

x=BankAccount("xxaas",1050)
print(x.get_balance())
x.deposit(500)
