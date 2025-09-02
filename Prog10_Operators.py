# Operators

"""
    Arithmetic Operators (+, -, *, /, %, **, //)
    Arithmetic operators are used with numeric values to perform common mathematical operations

    +: return addition of two values
    -: retuurns subtraction of two values
    *: returns multiplication of two values
    /: returns division of two numbers. The division operator (/) performs floating point division and always returns a float value
    %: returns the remainder of two values after division
    **: returns the power of a number
    //: returns division of two values after rounding it to the nearest whole number
"""
 
# x = int(input("Enter first number: "))
# y = int(input("Enter second number: "))

# print("Addition: ",x+y)
# print("Subtraction: ",x-y)
# print("Multiplication: ",x*y)
# print("Division: ",x/y)
# print("Modulus: ",x%y)
# print("Exponention: ",x**y)
# print("Floor Division: ",x//y)

"""
    Bitwise Operators (&, |, ^, ~, <<, >>)
    Bitwise Operators are used to compare (binary numbers)

    &: Sets each bit to 1 if both bits are 1
    |: Sets each bit to 1 if either bit is 1
    ^: Sets each bit to 1 if only one bit either of two is 1
    ~: Inverts all the bits
    <<: Shift the bits left
    >>: Shift the bits right
"""

# x = int(input("Enter first number: "))
# y = int(input("Enter second number: "))

# print("AND: ",x&y)
# print("OR: ",x|y)
# print("XOR: ",x^y)
# print("NOT: ",~x)
# print("Left Shift: ",x<<y)
# print("Right Shift: ",x>>y)

"""
    Assignment Operators (=, +=, -=, *=, /=, %=, //=, **=, &=, |=, ^=, <<=, >>=)
    Assignment Operators are used to asign values to variables

    =: Directly assign value
    +=: Add and assign value
    -=: Subtract and assign value
    *=: Multiply and assign value
    /=: Divide and assign value
    %=: Find modulus and assign value
    //=: Perform floor division and assign value
    **=: Raise to power and assign value
    &=: AND operation and assign value
    |=: OR operation and assign value
    ^=: XOR operation and assign value
    <<= Shift the bits left and assign value
    >>= Shift the bits right and assign value
"""

# a = 7
# print("Value of a is", a)

# a += 3
# print("Value of a after addition assignment is", a)

# a -= 5
# print("Value of a after subtraction assignment is", a)

# a *= 2
# print("Value of a after multiplication assignment is", a)

# a /= 4
# print("Value of a after division assignment is", a)

# a //= 3
# print("Value of a after floor division assignment is", a)

# a %= 5
# print("Value of a after modulus assignment is", a)

# a **= 2
# print("Value of a after power assignment is", a)

# a &= 6
# print("Value of a after bitwise and assignment is", a)

# a |= 3
# print("Value of a after bitwise or assignment is", a)

# a ^= 5
# print("Value of a after bitwise xor assignment is", a)

# a <<= 2
# print("Value of a after bitwise left shift assignment is", a)

# a >>= 2
# print("Value of a after bitwise right shift assignment is", a)

"""
    Comparison Operators (==, !=, >, <, >=, <=)
    Comparison Operators are used to compare two operators

    ==: returns True if both values are equal
    !=: returns True if both values are not equal
    >: returns True if first value is greater than second value
    <: returns True if first value is smaller than second value
    <=: returns True if first value is smaller than or equal to second value
    >=: returns True if first value is greater than or equal to second value
"""

# num1 = 10
# num2 = 20

# print("Is num1 equal to num2? ", num1 == num2)
# print("Is num1 not equal to num2? ", num1 != num2)
# print("Is num1 less than num2? ", num1 < num2)
# print("Is num1 greater than num2? ", num1 > num2)
# print("Is num1 less than or equal to num2? ", num1 <= num2)
# print("Is num1 greater than or equal to num2? ", num1 >= num2)


"""
    Logical Operators (and, or, not).
    Logical Operators are used to check if two or more conditional statements are true or not

    and: returns 1 if all conditions are true
    or: returns 1 if either condition is true
    not: return 1 if condition is false
"""

# A = 10
# B = 20
# C = 30

# if A > B and B > C:
#     print("Both conditions of 'and' are True.")
# else:
#     print("Both conditions of 'and' are not True.")

# if A > B or B > C:
#     print("At least one condition of 'or' is True.")
# else:
#     print("Both conditions of 'or' are not True.")

# if not A > B:
#     print("The condition after 'not' is True.")
# else:
#     print("The condition after 'not' is not True.")

"""
    Identity Operators (is, is not)
    Identity operators are used to compare the objects, not if they are equal, but if they are actually the same object, with the same memory location

    is: returns True if both variables are the same object
    is not: returns true if both variables are not the same object
"""

# x = 10
# y = 10
# z = 20

# print(x is y)
# print(x is z)
# print(x is not y)
# print(x is not z)

"""
    Membership Operators (in, not in)
    Membership operators are used to test if a sequence is presented in an object

    in: returns True if a sequence with the specified value is present in the object
    in not: returns True if a sequence with the specified value is not present in the object
"""

# x = ["apple", "banana"]

# print("banana" in x)
# print("banana" not in x)
# print("cherry" in x)
# print("cherry" not in x)
