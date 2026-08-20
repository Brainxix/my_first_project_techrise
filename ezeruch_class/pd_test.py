# first_number = int(input("enter a number: "))
# second_number = int(input("enter another number: "))

def calculate(first_number, second_number):
    if first_number > second_number:
        return first_number / second_number
# result = calculate(first_number, second_number)
# print(result)

    elif first_number < second_number:
        print(f"{first_number}⁻{-second_number} ")
        return first_number ** (-second_number)

    elif first_number == second_number:
        print(f"{first_number} * {second_number}")
        return first_number * second_number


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


