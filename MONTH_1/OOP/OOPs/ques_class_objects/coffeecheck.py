class CoffeePass:

    def __init__(self, coffees):
        self.coffees = coffees

    def is_available(self):
        # Write your condition here
        if self.coffees == 1:
            return True
        else:
            return False


obj1 = CoffeePass(5)
obj1.coffees -= 4

print(obj1.is_available())