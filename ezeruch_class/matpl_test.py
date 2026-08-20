
from pd_test import calculate

# first_number = int(input("Enter first number: "))
# second_number = int(input("Enter second number: "))

# result = calculate(first_number, second_number)
# print(result)

count = 1
while count < 3:
        
    try:
        first_number = int(input("enter a number: "))
        second_number = int(input("enter another number: "))

        result = calculate(first_number, second_number)
        print(result)

    except ValueError:
        print("Invalid input: please enter numbers only")
    except ZeroDivisionError:
        print("Error: cannot divide by zero")
    count +=1
else:
    print(" You do not have access to this function anymore")
