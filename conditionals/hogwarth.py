name = input("enter your name: ").title()

# if name == "Harry":
#     print("Gryffindor")
# elif name == "Ron":
#     print("Gryffindor")
# elif name == "Hermione":
#     print("Gryffindor")
# elif name == "Draco":
#     print("Slytherin")
# else:
#     print(" you no get house, you no go Hogwarts")

MATCH name:
    # case "Harry":
    #     print("Gryffindor")
    # case "Ron":
    #     print("Gryffindor")
    # case "Hermione":
    #     print("Gryffindor")
    case "Harry" |"Hermonie" | "Ron":
        print("Gryffindor")
    case "Draco":
        print("Slytherin")
    case _:
        print(" you no get house, you no go Hogwarts")
