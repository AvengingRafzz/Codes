# Dictionaries

"""
    Dictionaries in python are changeable, unordered collection of unique key:value pairs. They are faster because they allow us to access a value quickly by using hashing techniques
"""

capitals = {"USA":"Washington DC",
            "India": "New Delhi",
            "China": "Beijing",
            "Russia": "Moscow"}

# print(capitals)  # print all key:value pairs
# print(capitals['USA'])  # print a certain key:value pair
# print(capitals.get('Germany'))

"""
    get method does not interupt the flow of program. if a key is missing from dictionary and we try to access it then, normally it throws error and will interrupt the flow of the programn, but using get method it will return 'None' and the program will continue
"""

# print(capitals.keys())  # print all the keys present
# print(capitals.values())  # print all values present
# print(capitals.items())  # print all key:pairs

# capitals.update({"Germany": "Berlin"})  # update the dictionary
# capitals.update({"USA": "Chicago"})  # update an existing key
# capitals.pop("China")  # remove a certain key
# capitals.clear()  # clear the dictionary

# for key,value in capitals.items():
#     print(key, value)
