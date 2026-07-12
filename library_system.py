# =====================================================================
# ADVANCE SOFT LOGICS INTERNSHIP - WEEK 1 MINI PROJECT
# CONSOLE-BASED LIBRARY MANAGEMENT SYSTEM
# =====================================================================

class Book:
    def __init__(self, isbn, title, author):
        self.isbn = isbn
        self.title = title
        self.author = author
        self.is_borrowed = False  # Encapsulated state

    def __str__(self):
        status = "Borrowed" if self.is_borrowed else "Available"
        return f"ISBN: {self.isbn} | Title: '{self.title}' by {self.author} [{status}]"


class Member:
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.borrowed_books = []  # Composition: Member holds Book objects

    def borrow_book(self, book):
        if not book.is_borrowed:
            book.is_borrowed = True
            self.borrowed_books.append(book)
            return True
        return False

    def return_book(self, book):
        if book in self.borrowed_books:
            book.is_borrowed = False
            self.borrowed_books.remove(book)
            return True
        return False

    def __str__(self):
        borrowed_titles = ", ".join([b.title for b in self.borrowed_books]) or "None"
        return f"ID: {self.member_id} | Name: {self.name} | Borrowed: {borrowed_titles}"


class Library:
    def __init__(self):
        self.books = {}    # Maps ISBN -> Book Object
        self.members = {}  # Maps ID -> Member Object

    def add_book(self, isbn, title, author):
        if isbn not in self.books:
            self.books[isbn] = Book(isbn, title, author)
            print(f"Success: Added '{title}' to catalog.")
        else:
            print("Error: Book with this ISBN already exists.")

    def register_member(self, member_id, name):
        if member_id not in self.members:
            self.members[member_id] = Member(member_id, name)
            print(f"Success: Registered member '{name}'.")
        else:
            print("Error: Member ID already exists.")

    def search_books(self, query):
        print(f"\n--- Search Results for '{query}' ---")
        found = False
        for book in self.books.values():
            if query.lower() in book.title.lower() or query.lower() in book.author.lower():
                print(book)
                found = True
        if not found:
            print("No matching books found.")

    def borrow_book(self, member_id, isbn):
        member = self.members.get(member_id)
        book = self.books.get(isbn)
        
        if not member:
            print("Error: Member not found.")
            return
        if not book:
            print("Error: Book not found.")
            return
            
        if member.borrow_book(book):
            print(f"Success: {member.name} borrowed '{book.title}'.")
        else:
            print(f"Error: '{book.title}' is already borrowed.")

    def return_book(self, member_id, isbn):
        member = self.members.get(member_id)
        book = self.books.get(isbn)
        
        if member and book and member.return_book(book):
            print(f"Success: {member.name} returned '{book.title}'.")
        else:
            print("Error: Return transaction failed. Verify ID and ISBN.")


# -------------------------------------------------------------
# SIMULATED CONSOLE INTERFACE (FOR SYSTEM DEMO)
# -------------------------------------------------------------
if __name__ == "__main__":
    library = Library()

    print("=== 1. POPULATING LIBRARY ===")
    library.add_book("111", "Python OOP Guide", "Jane Smith")
    library.add_book("222", "Clean Code Basics", "Robert Martin")
    library.register_member("M001", "Iqra")

    print("\n=== 2. SEARCH FUNCTIONALITY ===")
    library.search_books("Code")

    print("\n=== 3. BORROWING A BOOK ===")
    library.borrow_book("M001", "222")
    
    print("\n=== 4. SEARCHING TO VERIFY STATE CHANGE ===")
    library.search_books("Clean Code")

    print("\n=== 5. RETURNING A BOOK ===")
    library.return_book("M001", "222")