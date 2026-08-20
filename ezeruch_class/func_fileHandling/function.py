'''
using *args and **kwargs
'''

# def greet_function(*name):
#     for names in name:
#         names = f" good morning", name
#         print(names)
# greet_function("Hanson","John", "Bethel")

# def build_profile(**details):
#     profile = {}
#     for key,value  in details.items():
#         profile[key] = value
#     return profile
# user = build_profile(name = "Hanson", age = 25, city = "Port Harcourt", state = " Rivers")
# print(user)




# def my_function(*numbers ):
#     """function that computes total"""
#     total = 0
#     for num in numbers:
#         total += num
#     return total

# print(my_function(1, 2, 3))
# print(my_function(10, 20, 30, 40))
# print(my_function(5))


# print(my_function.__doc__)


# name = "obi"
# def greet():
#     global name
#     name = "ada"
#     # return name
#     print(name)
# greet()


import pandas as pd
print(pd.__version__)