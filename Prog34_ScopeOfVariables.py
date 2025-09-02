# Scope of Variables

"""
    A variable is only available from inside the region it is created. This is called scope.
    A variable created inside a function belongs to the local scope. It is called as instance variable.
    A variable created inside the class belongs to class scope. it is called as class variable.
    A variable declared in the main body of python belongs to global scope. It is called as global variable
"""

# class Car:

#     wheels = 4  # class variable
    
#     def __init__(self,make,model,year,color):
#         self.make = make    # instance variable
#         self.model = model  # instance variable
#         self.year = year    # instance variable
#         self.color = color  # instance variable

#     def drive(self):
#         print(self.model,"is in driving mode")

#     def stop(self):
#         print(self.model,"has been stopped")

# car1 = Car("Ford", "Mustang", 2023, "red")
# car1.wheels = 2
# car2 = Car("Maruti", "Suzuki", 2022, "gray")
# car3 = Car("Toyota","Camry",2015,"Black")

# print(car1.wheels)
# print(car2.wheels)
# print(car3.wheels)