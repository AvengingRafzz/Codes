# List Comprehension

"""
    List Comprehension is a way to create a new list with less syntax. It can mimic certain lambda functions, and is easier to read
    Syntax:
    list = [expression for item in iterable]
    list = [expression for item in iterable if conditional]
    list = [expression (if/else) for item in iterable]
"""

# without list comprehension
# squares = []  # create an empty list
# for i in range(1,10+1):  # create a for loop
#     squares.append(i**2)  # define what each loop iteration should do
# print(squares)

# with list comprehension
# squares = [i**2 for i in range(1,10+1)]
# print(squares)

# even_squares = [x for x in squares if x % 2 == 0]  # this will only include the even numbers from the previous list
# print(even_squares)

# students = [100, 90, 80, 70, 60, 50, 40, 30, 20, 10, 0]
# passed_students = list(filter(lambda x : x >= 60, students))
# passed_students = [i for i in students if i >= 60]
# passed_students = [i if i >= 60 else "Failed" for i in students]
# print(passed_students)
