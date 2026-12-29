"""
    Library Management System
"""

class Book:
    def __init__(self, title, author, book_id, is_available):
        self.title = title
        self.author = author
        self.book_id = book_id
        self.is_available = is_available

    def display_info(self):
        print(f"ID: {self.book_id} | Title: {self.title} | Author: {self.author} | Available: {self.is_available}")

    def borrow(self):
        if self.is_available:
            self.is_available = False
            print("Book Borrowed Successfully!")
        else:
            print("Book Is Not Available!")

    def return_book(self):
        if not self.is_available:
            self.is_available = True
            print("Book Returned Successfully!")
        else:
            print("Book Is Already Available!")


class Member:
    def __init__(self, name, member_id):
        self.name = name
        self.member_id = member_id
        self.borrowed_books = []

    def display_info(self):
        print(f"Name: {self.name} | Member ID: {self.member_id} | Borrowed Books: {self.borrowed_books}")


member = Member('Amir', 12)
print(member.name)
member.display_info()









# book = Book('Hobbit', 'Tolkien', '12', True)
# book.display_info()
# book.borrow()
# book.return_book()