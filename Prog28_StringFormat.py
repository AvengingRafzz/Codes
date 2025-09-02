# String Format

"""
    String Format (str.format()) is an optional method that gives user more control when displaying output.
"""

# animal = "cow"
# item = "mooon"

# print("The " + animal + " jumped over the " + item)
# print("The {} jumped over the {}".format(animal, item))  
# print("The {0} jumped over the {1}".format(animal, item))  # positional arguments
# print("The {animal} jumped over the {item}".format(animal="cow", item="moon"))  # keyword arguments

# text = "The {} jumped over the {}"
# print(text.format(animal, item))

# name = "Rafzz"

# print("Hello, my name is: {}".format(name))
# print("Hello, my name is: {:10}. Nice to meet you".format(name))    # adds padding to the word
# print("Hello, my name is: {:<10}. Nice to meet you".format(name))   # adds padding to the right side (also by default)
# print("Hello, my name is: {:>10}. Nice to meet you".format(name))   # adds padding to the left side
# print("Hello, my name is: {:^10}. Nice to meet you".format(name))   # centers the word

# number = 3.14159

# print("The number pi is {:.2f}".format(number))  # to display only specific digits. This will alo round your number

# number = 1000

# print("The number pi is {:,}".format(number))  # to display comma after every 100's place
# print("The number pi is {:b}".format(number))  # to display number into binary
# print("The number pi is {:o}".format(number))  # to display number into octal
# print("The number pi is {:X}".format(number))  # to display number into hexadecimal
# print("The number pi is {:e}".format(number))  # to display number into scientific notation
