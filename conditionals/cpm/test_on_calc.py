name = input("Enter student's name: ")

english = float(input("Enter English score: "))
maths = float(input("Enter Mathematics score: "))
computer = float(input("Enter Computer Science score: "))

total = english + maths + computer
average = total / 3

if average > 100 or average < 0:
    print(f"Invalid score: {average}. \nScore must be between 0 and 100.")

elif average >= 70 and average <= 100:
    grade = "A"

elif average >= 60 and average < 70:
    grade = "B"

elif average >= 50 and average < 60:
    grade = "C"

elif average >= 45 and average < 50:
    grade = "D"

elif average >= 40 and average < 45:
    grade = "E"

elif average >= 0 and average < 40:
    grade = "F"

print("\n--- STUDENT RESULT ---")
print(f"Name: {name}")
print(f"Total Score: {total}")
print(f"Average Score: {average:.2f}")
print(f"Grade: {grade}")