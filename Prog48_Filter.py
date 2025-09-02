# Filter Function

"""
    Filter function (filter()) creates a collection of elements from an iterable for which a function returns true
    Syntax:
    filter(function, iteerable)
"""

friends = [("R", 19),
           ("M", 18),
           ("A", 20),
           ("S", 17),
           ("J", 16),]

age = lambda data: data[1] >= 18

buddies = list(filter(age,friends))

for i in buddies:
    print(i)