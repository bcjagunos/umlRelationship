from abc import ABC, abstractmethod

class Animal(ABC):
    @abstractmethod
    def speak(self): 
        pass

class Dog(Animal):
    def speak(self): 
        return "Woof!"

class Cat(Animal):
    def speak(self): 
        return "Meow!"

# Use
pets = [Dog(), Cat()]
for pet in pets:
    print(pet.speak())