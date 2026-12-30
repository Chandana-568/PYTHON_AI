class Product:

    discount = 10

    @classmethod
    def change_discount(cls, new_discount):
        cls.discount = new_discount


obj1 = Product()
obj2 = Product()

Product.change_discount(20)

print(obj1.discount)
print(obj2.discount)