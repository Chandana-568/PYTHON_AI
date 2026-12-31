class payment_system:
    def __init__(self,amount):
        self.amount= amount

    def pay(self):
        print('processing amount of: ', self.amount)

class CreditCard(payment_system):
    def pay(self):
        print("credit card payment of: ", self.amount ,"+2% processing fee")
class UPI(payment_system):
    def pay(self):
        print('upi payment of: ', self.amount , 'no fee included')
p1 = CreditCard(500)
p1.pay()

p2 = UPI(1000)

p2.pay()
        