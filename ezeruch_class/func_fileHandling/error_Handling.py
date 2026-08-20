''' a code thAT will run syntax error
because python can't comprehend the code'''
# for error in errors
    # pass

''' we have exception errors e.g value error,type error, zero division error, key error
There are different ways to catch errors but the most common is the "try and except block"

TRY: " TRY THIS CODE"
EXCEPT: "IF IT DOESN'T WORK RUN THIS"


'''
# user = int(input("enter a score : "))
# user2 = int(input("enter another number that will divide the score: "))

# result = user / user2
# print(result)


# user = (input("enter a score : "))
# user2 = (input("enter another number that will divide the score: "))
# try:
#     result = int(user / user2)
#     print(result)
# except ZeroDivisionError:
#    print(" use a  number greatr than zero")
# except ValueError:
#     print("check your vaues")
# except TypeError:
#     print("check your data type")

# names = []
# for i in range(5):
#     name = input(f"Enter name {i + 1}: ")
#     names.append(name)

# print("names in the list are: ")
# print(names)

scores = [1,2,3,4,5]
user_input = input("enter any number: ")

try:
    a = int(user_input)
    for score in scores:
        added = score + a
        print(added)
        
except ValueError:
    print("Please enter a valid number.")