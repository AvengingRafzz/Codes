# Abstract Classes

"""
    Abstract classes are more like of templates of a class. It prevents the user from creating an object of that class. It compels a user to override abstract methods in a child class

    abstract class: A class which contains one or more abstract methods
    abstract method: a method that has a declaration bt does not have an implementation
"""
# from abc import ABC, abstractmethod

# class Vehicle(ABC):

#     @abstractmethod
#     def go(self):
#         pass

#     @abstractmethod
#     def stop(self):
#         pass

# class Car(Vehicle):

#     def go(self):
#         print("Car is going")

#     def stop(self):
#         print("Car stopped")

# class Bike(Vehicle):

#     def go(self):
#         print("Bike is going")

#     def stop(self):
#         print("Bike stopped")

# vehicle = Vehicle()  # Not allowed, show error
# print(vehicle.go())

# car = Car()
# print(car.go())
# print(car.stop())

# bike = Bike()
# print(bike.go())
# print(bike.stop())
