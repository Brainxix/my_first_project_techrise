import datetime

# def greet(name):
date = datetime.datetime.now()

hour = int(date.strftime("%H"))

message = "Good"
name = input("enter your name: ").strip().capitalize()


if hour < 12:
    message += " morning"
elif hour < 16:
    message += " afternoon"
elif hour < 18:
    message += " evening"
else:
    message += " night"
print(f"Hello {name}, {message}!")