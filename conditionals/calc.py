print("Welcome to Brainxix's calculator! ")
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

print("select an operation: \n A) Addition \n B) Subtraction \n C) Multiplication \n D) Division")

option = input("==>").upper()

if option == "A":
    print(f" the sum of {num1} and {num2} is: {num1 + num2}")

elif option == "B":
    print(f" the difference of {num1} and {num2} is: {num1 - num2}")

elif option == "C":
    print(f" the product of {num1} and {num2} is: {num1 * num2}")

elif option == "D":
    print(f" the quotient of {num1} and {num2} is: {num1 / num2}")
    
else:
    print(f'invalid option, {option}')