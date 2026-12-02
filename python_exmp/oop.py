"""
    OOP Part 2
"""


class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def show_info(self):
        print(f"{self.title} by {self.author}")


book = Book("Hobbit", 'Tolkein')
book.show_info()

