# Dictionary Comprehensions

"""
    Dictionary Comprehensions are used to create dictionaries using an expression can replace for loops and certain lambda functions
    Syntax:
    dictionary = (key: expression for (key,value) in iterable)
    dictionary = (key: expression for (key,value) in iterable if condition)
    dictionary = (key: (if/else) for (key,value) in iterable)
    dictionary = (key: function(value) for (key,value) in iterable)
"""

# citiesF = {'New York': 32, 'Boston': 75, 'Los Angeles': 42, 'Chicago': 50}

# citiesC = {key: round((value-32)*5/9) for (key, value) in citiesF.items()}

# print(citiesC)

# weather = {'New York': 'snowing', 'Boston': 'sunny', 'Los Angeles': 'sunny', 'Chicago': 'cloudy'}

# sunnyweather = {key: value for (key,value) in weather.items() if value == 'sunny'}

# print(sunnyweather)

# citiesF = {'New York': 32, 'Boston': 75, 'Los Angeles': 42, 'Chicago': 50}

# citiesDesc = {key: ("sunny" if value >= 50 else "snowy") for (key,value) in citiesF.items()}

# print(citiesDesc)

# def checkTemp(value):
#     if value >= 50:
#         return "sunny"
#     else:
#         return "snowy"

# citiesF = {'New York': 32, 'Boston': 75, 'Los Angeles': 42, 'Chicago': 50}

# citiesDesc = {key: checkTemp(value) for (key,value) in citiesF.items()}

# print(citiesDesc)