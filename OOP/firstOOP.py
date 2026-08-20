# # class myClass:
# #     x = 5
# # class1 = myClass()
# # print(type(class1))
# # print(class1.x)

# # class1 = myClass()
# # class2 = myClass()
# # print(class1 is class2)

# class Dog():
#     def __init__(self, name, breed, color, purpose, gender):
#         self.name = name
#         self.breed = breed
#         self.color = color
#         self.purpose = purpose
#         self.gender = gender

#     def speak(self):
#         print("Woof Woof")

# dog1 = Dog("Loki", "German Shepherd", "Black", "Security","Male")
# # print(dog1.name)
# # print(dog1.breed)
# # print(dog1.color)
# # print(dog1.purpose)
# # print(dog1.gender)

# class book():
#     def __init__(self, title, auhtor, date_created, prize):
#         self.title= title
#         self.author = prize
#         self.date_created = date_created
#         self.prize = prize

# book1 = book(
#     "Half of a yellow sun",
#     "Hanson Ezegbu",
#     "18 June 2020",
#     "29000"
#     )
# # print(book1.title)
# # print(book1.author)
# # print(book1.date_created)
# # print(book1.prize)

# #encapsulation
# class User():
#     def __init__(self, username, password):
#         self.username = username
#         self.__password = password

#     def get_password(self):
#         return self.__password
    
# # user1 = User("coded","1234")
# # user2 = User("decoded","5678")
# # print(user1.get_password())
# # print(user1.username)


# #inheritance
# class Animal():
#     def __init__(self, name, breed, color, animal_type):
#         self.name = name
#         self.breed = breed
#         self.color = color
#         self.animal_type = animal_type

#     def get_details(self):
#         return f" Type: {self.animal_type}\nBreed:{self.breed}\nColor: {self.color}\n Name: {self.name}"

# animal= Animal("Desire", "NKita","Black"," AGRESSIVE FEMALE")
# print(animal.get_details())
# # class Dog(Animal):
# #     def speak(self):
# #         return "Woof Woof"

# # class cat(Animal):
# #     def speak(self):
# #         return "Meow Meow"

# # class goat(Animal):
# #     def speak(self):
# #         return "bleet bleet"

# # class lion(Animal):
# #     def speak(self):
# #         return "roar roar"

# # # dog1 = Dog("Lisa", "Nkita", "White", "Female")
# # # cat1 = cat("blake", "tiger", "White", "Female")
# # # goat1 = goat("jil", "hausa goat", "White", "Female")
# # # lion1 = lion("Lora", "king", "White", "Female")

# # for Animal in [dog1,cat1, goat1, lion1]:
# #     print(Animal.speak())
# # # print (dog1.speak())
# # # print (cat1.speak())
# # # print (goat1.speak())
# # print (lion1.speak())


# # print (dog1.breed)
# # print (dog1.animal_type)
# # print (dog1.color)


class person():
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def greet(self):
        print("Good morning, Senior developer" + self.name)
        
    # def tutor2(self,name,age):
    #     pass
p1 = person(" Brain", 20)
p2 = person(" Kelchi", 80)
p1.greet()
p2.greet()
p1.age = 150


