# # import os   # os module
# # os.getcwd(Techrise_Practice)   #fetchig the folder u want to work with
# # # print(f"I'm currnetly in this folder: {working_dir}")

# # # #creting a new directory
# # # new_directory = "new_dir"
# # # os.mkdir(new_directory)
# # # print(f"The directory {new_directory} has been created sucessfully. \n thank you")


# # # #listing the content of a direectory
# # # content = os.listdir(working_dir)

# # # print(f"this is content os my directory{content}")

# # # new_directory = r"C:\Program Files\Avast Software\Browser\Application\SetupMetrics"
# # # os.chdir(new_directory)
# # # print(f"The workind directory has been changed successfuly")

# # # file = open("data.txt", "r") #read mode
# # # file = open("data.txt", "w") #write mode
# # # content = os.listdir("file")#list directory
# # # print(content)

# # ''' open keeps the file open 
# # while with open closes the file when you are done using that file '''

# # with open("data.txt", "w") as file:
# #     file.write(" This is line 1 \n")
# #     file.write(" This is line 2 \n")

# #     lines = ['line 1\n', 'line 2\n','line 3\n']
# #     file.writelines(lines)






# # import os

# # # Get current working directory
# # working_dir = os.getcwd()
# # print(f"I'm currently in this folder: {working_dir}")

# # # Write to data.txt
# # with open("data.txt", "a") as file:
# #     file.write("This is line 1\n")
# #     file.write("This is line 2\n")

# #     lines = ["line 1\n", "line 2\n", "line 3\n"]
# #     file.writelines(lines)

# # print("Data has been written successfully.")

# # # Verify file exists
# # # print(os.listdir())

# # #reading files
# # with open ('data.txt', 'r') as file:
# #     content = file.readlines()
# #     print(content[0])

# # with open("data.txt", "r") as file:
# #     for line in file:
# #     #processes one line at a time
# #         print(line)

# ''' working with .csv files'''

# import csv

# data = [
#     ["User_id", "Name", "Age", "City"],
#     [1, "Desire", 19, "Abia"],
#     [2, "Henrietta", 20, "Aba"],
#     [3, "Desire Henrietta", 21, "Aba south"]
# ]
# # with open("data.csv", "w", newline= "") as file:
# with open("data.csv", "w") as file:

#     writer = csv.writer(file)
#     writer.writerows(data)
#     print("CSV file created successfuly")


# with open("data.csv", "r") as file:

#     reader = csv.reader(file)
#     headers = next(reader)
#     print(f"columns:{headers}")

#     #process data rows
    
#     for row in reader:
#         user_id = row
#         name = row
#         age = row
#         city = row
#         print (f"  user{user_id}:, {name}, {age} years old, form {city}")
