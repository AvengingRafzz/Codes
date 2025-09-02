# Time Module

"""
    This module provides functions to work with time. It includes functionality for getting the current date and time.

    epoch = a date and time from which a computer measures system time.  (reference point)
"""

import time

# print(time.ctime(0))  # convert a time expressed in seconds since epoch to a readable string

# print(time.time())  # return current seconds since epoch

# print(time.ctime(time.time()))  # returns current time

# time_object = time.localtime()  # returns a time object based on the current time
# time_object = time.gmtime()  # returns a time tuple representing UTC (Coordinated Univaersal Time)
# local_time = time.strftime("%B %d %Y %H:%M:%S", time_object)  # returns formatted time_object to make it more readable 
# print(local_time)
