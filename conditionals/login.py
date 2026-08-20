"""
username and password

"""
user = {
    "Hanson" : "1234",
    "John" : "6776"
}

username = input(" enter your username: ")
password = (input(" enter a password: "))

for u,k in user.items():
    if username == u and password == k:
        print("Login Successful")
        break
else:
    print("invalid login details")
    

# if username == "Brainxix":
#     print(" username confirmed")

# else:
#     print(" invalid username")

# if password == 123456:
#     print("password confirmed")

# else:
#     print(" invalid password")

