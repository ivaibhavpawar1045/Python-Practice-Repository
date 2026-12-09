
"""
Problem:  Program that use Single inheritance

Platform: Perplexity

Difficulty: easy 

"""


class Animal:
    def eat(self):
        print("Animal is eating")


class Dog(Animal):
    def bark(self):
        print("Dog is barking")


dog = Dog()

dog.eat()   # Inherited from Animal
dog.bark()  # Defined in Dog