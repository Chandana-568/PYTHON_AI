class Product_bill:
    def __init__(self, price , quantity):
        self.price = price
        self.quantity = quantity
    def calculate_bill(self):
        total_price = self.price * self.quantity
        return total_price

obj1 = Product_bill(2,10)

print(obj1.calculate_bill())