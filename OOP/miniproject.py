class Book():
    def __init__(self, title, author, isbn, is_borrowed = False):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.is_borrowed = is_borrowed

    

class Member():
    def __init__(self, name, member_id, borrowed_books:list):
        self.name = name
        self.member_id = member_id
        self.borrowed_books = borrowed_books
    
    def borrow(self, book):
        book.is_borrowed = False
        self.borrowed_books.append(book)
        return book

    def return_books(self,book):
        if book.is_borrowed:
            book.is_borrowed = False
            self.borrowed_books.pop(book)
        else:
            return False

class Library():
    def __init__(self,books=[], members=[]):
        self.books = books
        self.members = members

    def add_book(self,book):
        self.books.append(book)
        print(f"successfully added {book.title}")
    
    def register_member(self, member):
        self.members.append(member)
        print(f" successfully added {member.name}")

    def show_available_books(self):
        return self.books

book1 = Book("Othello", "Shakesspare","99939393")
book2 = Book("half of the yellow sun", "hanson","982762622")
book3 = Book("one more night", "chibuoke","929662181")

member1= Member("Emeka", "12", [])
member2= Member("Hanson", "17", [])
member3= Member("John", "19", [])

Library1 = Library()

Library1.add_book(book1)
Library1.add_book(book2)
Library1.add_book(book3)

for book in Library1.show_available_books():
    print(book.title)

Library1.register_member(member1)
Library1.register_member(member2)
Library1.register_member(member3)



# print(book1.author)
# print(book1.title)
# print(book1.isbn)
# print(book1.is_borrowed)