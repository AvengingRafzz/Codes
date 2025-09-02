# Duck Typing

"""
    Duck typing is a concept where the class of an object is less important than the methods/attributes that that class may have. Class type is not checked if minimum methods.attributes are present.
    It is based on the popular phrase "If it walks like a duck, and it quacks like a duck, then it must be a duck." 
"""

# class Duck:

#     def walk(self):
#         print("Duck is walking")

#     def talk(self):
#         print("Quack! Quack!")

# class Chicken:

#     def walk(self):
#         print("Chicken is running")

#     def talk(self):
#         print("Cluck! Cluck!")

# class Person:

#     def catch(self, duck):
#         duck.walk()
#         duck.talk()
#         print("You caught the animal")

# duck = Duck()
# chicken = Chicken()
# person = Person()

# person.catch(duck)
# person.catch(chicken)  # Does not show error since class 'chicken' and 'duck' both have same methods/attributes