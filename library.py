class Book:
    def __init__(self, title, author, year, available=True):
        self.title = title
        self.author = author
        self.year = year
        self._available = available

    @property
    def available(self):
        return self._available
    
    @available.setter
    def available(self, value):
        self._available = value

    def display_info(self):
        return f"'{self.title}' by {self.author}, published in {self.year}. Available: {'Yes' if self._available else 'No'}"
    
    def borrow_book(self):
        if self._available:
            self._available = False
            return f"You have borrowed '{self.title}'."
        
        else:
            return f"Sorry, '{self.title}' is currently not available."
    
    def return_book(self):
        self._available = True
        return f"You have returned '{self.title}'."
    

class Members:
    def __init__(self, name, borrowed_books=None):
        self.name = name
        if borrowed_books is None:
            self.borrowed_books = []
        else:
            self.borrowed_books = borrowed_books

    def borrow(self, book):
        if book.available:
            book.borrow_book()
            self.borrowed_books.append(book)
            return f"{self.name} borrowed '{book.title}'."
        else:
            return f"Sorry, '{book.title}' is not available for borrowing."
        
    def return_book(self, book):
        if book in self.borrowed_books:
            book.return_book()
            self.borrowed_books.remove(book)
            return f"{self.name} returned '{book.title}'."
        else:
            return f"{self.name} did not borrow '{book.title}'."
        
    def list_borrowed_books(self):
        if self.borrowed_books:
            return f"{self.name} has borrowed: " + ", ".join(book.title for book in self.borrowed_books)
        else:
            return f"{self.name} has not borrowed any books."
        
class Library:
    def __init__(self):
        self.books = []
        self.members = []

    def add_book(self, book):
        self.books.append(book)
        return f"Added '{book.title}' to the library."

    def register_member(self, member):
        self.members.append(member)
        return f"Registered member: {member.name}"

    def find_book(self, title):
        for book in self.books:
            if book.title == title:
                return book
        return None

    def find_member(self, name):
        for member in self.members:
            if member.name == name:
                return member
        return None
    

book1 = Book("1984", "George Orwell", 1949, available=True)
book2 = Book("The Hobbit", "J.R.R. Tolkien", 1937, available=False)
book3 = Book("To Kill a Mockingbird", "Harper Lee", 1960, available=True)


member1 = Members("Alice")
member2 = Members("Bob")


print(book1.display_info())
print(book2.display_info())
print(book3.display_info())

library = Library()
library.add_book(book1)
library.add_book(book2)
library.add_book(book3)

member1 = Members("Alice")
member2 = Members("Bob")

library.register_member(member1)
library.register_member(member2)


print(member1.borrow(book1))
print(member2.borrow(book2))

print(member1.list_borrowed_books())
print(member2.list_borrowed_books())
