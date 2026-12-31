"""class Animal():
    def sound(self):
        print("animals make sound")

class Dog(Animal):
    def sound(Self):
        print("barking")

class cat(Animal):
    def sound(Self):
        print("meow..")

animals = [Dog() ,cat()]

for a in animals:
    a.sound()
    """


from abc import ABC, abstractmethod

class Animal(ABC):
    @abstractmethod
    def sound(self):
class Dog(Animal):
    pass
