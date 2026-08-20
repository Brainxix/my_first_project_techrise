list1 = ['obi', 'ada', 'eric', 'Hanson','john', 'peter','jude', 'michael', 'james', 'mary']
list2 = ['gift', 'solo', 'eze','']
# LIST= list1 + list2 
# print(LIST)
 

# list1.insert(1, "Hanson") == ['obi', 'ada', 'eric', peter, 'Hanson']
# list1.extend(list2)
# for i in /list1:
# list1.remove('Hanson')
# list1.pop(2)
# list3 =[]
# for x in list1[0:2]:
#     # if x % 2 == 0:
#         list3.append(x)

# list3 =list1[0::2]


# list3 = [list1[i] for i in range(len(list1)) if i % 2 == 0]
# list3 = [i for i in range (0, 51) if i % 5 == 0]
# print(list3)


#working with tuples
mytuple = ('John', 'Brain', 'Solomon', 'Hanson', 'Michael', 'James', 'Mary')
print(type(mytuple))

#working with set

myset = {'apple', 'banana', 'orange', 'grape', 'melon', 'apple', 'banana','watermelon', 'cherry','lemon'}
print(myset)

my_dict = {
    'name': 'John',
    'age': 30,
    'city': 'New York'
}
print(f"Name: {my_dict['name']}, Age: {my_dict['age']}, City: {my_dict['city']}")
print(f" I MET {my_dict['name']} IN {my_dict['city']} AND HE IS {my_dict['age']} YEARS OLD")



a = 35
b = 50
if a > b:
    print("a is greater than b")