class BankAccount:
    def __init__(self, name , balance):
        self.name = name
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
        else:
            print("sorry said operations cannot be performed")

    def get_balance(self):
        return self.__balance

account1 = BankAccount('rupa' , 2000000)
print(account1.get_balance())

account1.deposit(2000)
print(account1.get_balance())
account1.withdraw(2000)

print(account1.get_balance())
        
        