# for row in range(1,5):
#     for col in range (row):
#         print("# ", end="")
#     print()

#     #or

# for row in range(4):
#     for col in range (row + 1):
#         print("# ", end="")
#     print()

# list1 = [ 1,2,3,4,5,6]
# for num in list1:
    # print(num)

#to print 4 rows and 4 cols
# for row in range(4):
#     for col in range (4):
#         print("#", end="")
#     print()


#to print one row less downwards

# for row in range(4):
#     for col in range (4-row):
#         print("#", end="")
#     print()

#FUNCTIONS

# def add(a,b):
#     return a + b
# result = add(59,66)
# print(result)


# def greeting( name = "Hanson"):
#     print(f"Hello {name}")
# greeting("John")

# def greeting( name, age):
#     print(f"my name is {name} and i am {age} years old ")
# greeting(age=16,name="John")

def greeting(name, age, gender):
    print(f"my name is {name} and i am {age} years old, and I am a {gender} ")
greeting("Hanson",gender="man", age= 26)
