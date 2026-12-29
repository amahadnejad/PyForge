"""
    Library Management System
"""

class Book:
    def __init__(self, title, author, book_id, is_available=True):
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
        print(f"Name: {self.name} | Member ID: {self.member_id} | Borrowed Books: ")
        for book in self.borrowed_books:
            print(book.title)


class Library:
    def __init__(self):
        self.books = []
        self.members = []

    def add_book(self, book):
        for existing_book in self.books:
            if book.book_id <= 0:
                print("Invalid Book ID!")
                return

            if existing_book.book_id == book.book_id:
                print("Book Already Exists!")
                return

        self.books.append(book)
        print("Book Added SuccessFully!")

    def add_member(self, member):
        for existing_member in self.members:
            if member.member_id <= 0:
                print("Invalid Member ID!")
                return

            if existing_member.member_id == member.member_id:
                print("Member Already Exists!")
                return
        self.members.append(member)
        print("Member Added SuccessFully!")

    def find_book(self, book_id):
        for book in self.books:
            if book.book_id == book_id:
                return book
        return None


    def find_member(self, member_id):
        for member in self.members:
            if member.member_id == member_id:
                return member
        return None

    def display_books(self):
        if self.books:
            for book in self.books:
                book.display_info()
        else:
            print("No Books Available!")

    def display_members(self):
        if self.members:
            for member in self.members:
                member.display_info()
        else:
            print("No Members Available!")

    def borrow_book(self, book_id, member_id):
        member = self.find_member(member_id)
        book = self.find_book(book_id)

        if book and member:

            if book in member.borrowed_books:
                print("This Member Already Borrowed This Book!")
                return

            if book.is_available:
                book.borrow()
                member.borrowed_books.append(book)
            else:
                print("Book Is Not Available!")

        else:
            print("Member or Book Not Found!")

    def return_book(self, book_id, member_id):
        book = self.find_book(book_id)
        member = self.find_member(member_id)

        if book and member:

            if book in member.borrowed_books:
                book.return_book()
                member.borrowed_books.remove(book)

            else:
                print("This Book Was Not Borrowed By This Member!")
        else:
            print("Member or Book Not Found!")


# ---- Test ----

# Creating Object
library = Library()

book1 = Book("Python Basics", "John Doe", 101)
member1 = Member("Amir", 1)

library.add_book(book1)
library.add_member(member1)

book2 = Book("Django Basics", "Mac Nas", 102)
member2 = Member("Ali", 2)

library.add_book(book2)
library.add_member(member2)

library.borrow_book(101, 1)
library.borrow_book(102, 2)

print('----\n')

library.display_books()

print('----\n')

library.display_members()

print('----\n')

library.return_book(101, 1)

print('----\n')

library.display_books()

print('----\n')

library.display_members()


