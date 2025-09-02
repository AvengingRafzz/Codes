# Higher Order Functions

"""
    Higher-order functions are functions that take other functions as arguments or return a function. They allow us to create more complex and reusable code structures. This is possible in python, because functions are also treated as objects in python.
"""

# def loud(text):
#     return text.upper()

# def quiet(text):
#     return text.lower()

# def hello(func):
#     text = func("Hello")
#     print(text)

# hello(loud)
# hello(quiet)

# def divisior(num_x):
#     def dividend(num_y):
#         return num_y / num_x
#     return dividend

# divide_by_3 = divisior(3)
# print(divide_by_3(12))