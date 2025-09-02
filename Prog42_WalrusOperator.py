# Walrus Operator

"""
    Walrus Operator (:=) is a new feature starting from Python 3.8
    It allows assignment expressions to be used as conditions in if, while and for loops. It is used for assigning values to variables as part of a larger expression.
"""

# happy = True  # takes more lines directly
# print(happy)

# if happy := True: print("I am Happy!")  # shortens the code


# without walrus operator
# foods = list()

# while True:
#     food = input("What food do you like?: ")
#     if food == "quit":
#         break
#     foods.append(food)

# with walrus operator
# foods = list()

# while food:= input("What food do you like?: ") != "quit":
#     foods.append(food)