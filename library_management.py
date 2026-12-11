
class Library:

    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)
        print(book, "added successfully")

    def remove_book(self, book):
        if book in self.books:
            self.books.remove(book)
            print(book, "removed successfully")
        else:
            print("Book not found")

    def issue_book(self, book):
        if book in self.books:
            self.books.remove(book)
            print(book, "issued successfully")
        else:
            print("Book not available")

    def return_book(self, book):
        self.books.append(book)
        print(book, "returned successfully")


library = Library()

library.add_book("Python Programming")
library.add_book("Java Programming")

library.issue_book("Python Programming")
library.return_book("Python Programming")

library.remove_book("Java Programming")

print("Available Books:", library.books)
