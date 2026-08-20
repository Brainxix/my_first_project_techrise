# scores = [20,30,40,50]

# for score in scores:
# #     print(f" this is your score:{score}")

# names = [ "JOhn", "HANSON", "KATE"] 
# for name in names:
#     print(f" Good morning {name} ")

    #using for loops on dictionaries

# db_config = {
#     "host": "db.techrise.ng",
#     "port": 5432,
#     "name": "analyticd_db",
#     "max_connections": 50
# }
# for key in db_config:
#     print(key)

# for values in db_config.values():
#     print(values)

# for key,value in db_config.items():
#     print(f" {key} : {value}")

# db_config = {
#     "host": ["db.techrise.ng", "red"],
#     "port": [5432, 564],
#     "name": ["analyticd_db", "simple"],
#     "max_connections":[ 50, 60]
# }

# for key in db_config:
#     print(key)

# for values in db_config.values():
#     print(values)

# for key,values in db_config.items():
#     print(values)
#     for value in db_config.values():
#         print(value)
#     #  print(f" {key} : {value}")



    #while loop
# count = 0
# while count <=4:
#     print("we have eaten launh")
#     count +=1


# command = ""
# while command != "exit":
#     command = input("Enter any command: ")
#     print(command)

# count = 1
# ages = []
# while count <= 5:
#     user_age = input("how old are you?: ").strip()
#     if user_age.isdigit():
#         ages.append(user_age)
#         count +=1
#     else:
#         print(" Write your age in figure")
    
    
# print (ages)
# for age in ages:
#     print(f" I am {age} years old")

#using break statement, continue and pass

# count = 1
# ages = []
# while count <= 5:
#     user_age = input("how old are you?: ").strip()
#     if user_age.isdigit():
#         ages.append(user_age)
#         count +=1
#     else:
#         print(" Write your age in figure")
#         break
    
# print (ages)
# for age in ages:
#     print(f" I am {age} years old")

#using pass

# count = 1
# ages = []
# while count <= 5:
#     user_age = input("how old are you?: ").strip()
#     if user_age.isdigit():
#         ages.append(user_age)
#         count +=1
#     else:
#         print(" Write your age in figure")
#         pass
    
# print (ages)
# for age in ages:
#     print(f" I am {age} years old")







# Break: stop as soon as a problem is found


# pipeline_stages = ['extract', 'transform', 'validate', 'load']
# failed_stage = 'validate'

# for stage in pipeline_stages:
#     print(f" running  stage: {stage}")
#     if stage == failed_stage:
#         print(f"FAILURE at stage '{stage}'. stopping pipeline. ")
#         break
    
#     # CONTINUE: stop null/ missing records

#     records = [
#         {"id": 1, "value":500},
#         None, # corrupt/ missing records
#         {"id": 3, "value":750},
#         None,
#         {"id": 5, "value":300},

#     ]

#     total = 0
#     for record in records:
#         if record is None:
#             print(" Skipping null record...")
#             continue # skip this iteration, go to next reord
#         total += record["value"]

#     print(f"Total value of valid records: {total}") #1550

""" class work"""


# records = [
#         {"apple": 1, "cost":500},
#         None, # corrupt/ missing records
#         {"banana": 3, "cost":750},
#         None,
#         {"pawpaw": 5, "cost":300},
#         {"orange": 7, "cost":900},
#         {"mango": 3, "cost":400},
#         {"tangerin": 5, "cost":920},

#     ]

# # total = 0
# for record in records:
#     if record is None:
#         print(" Skipping null record...")
#         continue # skip this iteration, go to next reord
    
#     total = record["cost"]
#     print(f" the cost for each fruit is {total}")
    # print(f"Total cost of fruits in records: {total}") #1550


''' creating a function'''

def greet_user(name): # name is the parameter
    message = f" Welcome to the  platform, {name}!"
    # return message #return the result
    print(message)
    #calling the function- providing an argument
greet_user("Brainxix😊😊")
# print(result)

