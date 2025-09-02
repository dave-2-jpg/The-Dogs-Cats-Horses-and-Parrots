from animalClass import Animal
import random
import sys
import inspect

class Dog(Animal):
    weight = random.randint(2, 90) #in kg
    price = 100
    value = price
    treatEaten = 15
    def wants_play(self):
       print(f"{self.name} wants to go on a walk!")


class Cat(Animal):
    weight = random.randint(2, 6) #in kg
    price = 500
    value = price
    treatEaten = 5
    def wants_play(self):
        print(f"{self.name} wants to play with a yarn-ball")


class Horse(Animal):
    weight = random.randint(300, 1000) #in kg
    price = 1000
    value = price
    treatEaten = 50
    def wants_play(self):
        print(f"{self.name} wants to go for a ride!")


class Parrot(Animal):
    weight = random.randint(1, 4) #kg
    price = 5000
    value = price
    treatEaten = 2
    def wants_play(self):
        print(f"{self.name} wants to talk with you!")

if __name__ == '__main__':
    current_module = sys.modules[__name__]
    print("INHERITED CLASSES")
    for name, obj in inspect.getmembers(current_module):
        if inspect.isclass(obj) and name != 'Animal':
            print(f"-{name}")
