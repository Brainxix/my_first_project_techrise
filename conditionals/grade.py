"""
Take an input asking user to enter a score.
check if the user score is 70 and above
return "A" if user score is 70 and above
return "B" if user score is between 60 and 69(inclusive)
return "C" if user score is between 50 and 59(inclusive)
return "D" if user score is between 40 and 49(inclusive)
return "E" if user score is between 30 and 39(inclusive)
return "F" if user score is below 30
"""

score = float(input("Enter your score: "))
# if score > 100 or score < 0:
#     print("score must be between 0 and 100.")

if score >= 70 and score <= 100:
    print("Your grade is A")
elif score >= 60 and score < 70:
    print("Your grade is B")
elif score >= 50 and score < 60:
    print("Your grade is C")
elif score >= 40 and score < 50:
    print("Your grade is D")
elif score >= 30 and score < 40:
    print("Your grade is E")
elif score >= 0 and score < 30:
    print("Your grade is F")
else:
    print(f"Invalid score: {score}. \n Score must be between 0 and 100.")