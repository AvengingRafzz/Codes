# Exception Handling

"""
    Exception are events detected during execution that interupts the normal flow of a program. It has to be handled or it can cause the program to crash.

    Python provides try and except method to catch the exception and let the program to continue and not cause it to crash.

    If an exception occurs in the code written in try and catch block then it will not interrupt the flow of program and exception will be handled.
"""

# try:
#     numerator = int(input("Enter a numerator: "))
#     denominator = int(input("Enter a denominator: "))
#     result = numerator / denominator
# except ZeroDivisionError:
#     print("You cannot divide by 0")
# except ValueError:
#     print("Invalid input. Please enter integer values.")
# except Exception as e:
#     print(e)
# else:
#     print(result)
# finally:
#     print("This is the end of the program.")