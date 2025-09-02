# Inheritance

"""
    Inheritance allows us to define a class that inherits all the methods and properties from another class. Parent class is the class being inherited from, also called base class. Child class is the class that inherits from another class, also called derived class.
"""

# class Animal:

#     alive = True

#     def eat(self):
#         print("Animal is eating")

#     def sleep(self):
#         print("Animal is sleeping")

# class Dog(Animal):  # Dogs inherit from Animals. They have all the properties of animals, plus some new ones.
#     def run(self):
#         print("Dog is running")

# class Fish(Animal):
#     def swim(self):
#         print("Fish is swimming")

# class Hawk(Animal):
#     def fly(self):
#         print("Hawk is flying")

# dog = Dog()
# fish = Fish()
# hawk = Hawk()

# print(dog.alive)
# fish.eat()
# hawk.sleep()

# dog.run()
# fish.swim()
# hawk.fly()

"""
    Multi-level Inheritance is applicable when a derived (child) class acts as a base (parent) class to another derived (child) class
"""

# class Organisms:

#     alive = True

# class Animal(Organisms):
#     def eat(self):
#         print("Animal is eating")

# class Dog(Animal):
#     def bark(self):
#         print("Dog is barking")

# dog = Dog()

# print(dog.alive)
# print(dog.eat())
# print(dog.bark())

"""
    Multiple Inheritance is applicable when a child class is derived from more than one parent class
"""

# class Prey:

#     def flee(self):
#         print("Prey is fleeing")

# class Predator:

#     def hunt(self):
#         print("Predator is hunting")

# class Rabbit(Prey):
#     pass

# class Hawk(Predator):
#     pass

# class Fish(Prey, Predator):
#     pass

# rabbit = Rabbit()
# hawk = Hawk()
# fish = Fish()

# rabbit.flee()
# hawk.hunt()
# fish.flee()
# fish.hunt()