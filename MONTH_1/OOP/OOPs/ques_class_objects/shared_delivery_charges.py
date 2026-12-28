class order:
    delivery_charges = 40
    def __init__(self, prices):
        self.prices= prices

    def calculate_bill(self):
        return self.prices + order.delivery_charges        
o1 = order(200)
o2 = order(300)

print(o1.calculate_bill())
print(o2.calculate_bill())

        