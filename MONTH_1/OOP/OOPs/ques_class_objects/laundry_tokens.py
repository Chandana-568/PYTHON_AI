class laundry:
    def __init__(self, tokens):
        self.tokens = tokens
    def recharge(self, amount):
        self.amount = amount
        self.tokens += amount
    def consume(self, amount):
        self.amount= amount
        self.tokens -= amount
obj1 = laundry(10)
obj1.recharge(5)
obj1.consume(3)

obj2 = laundry(20)
obj2.recharge(5)
obj2.consume(3)



print(obj1.tokens)
print(obj2.tokens)

        