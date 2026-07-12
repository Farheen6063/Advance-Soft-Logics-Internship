# =====================================================================
# ADVANCE SOFT LOGICS INTERNSHIP - WEEK 1: 10 OOP PRACTICE EXERCISES
# =====================================================================

# -------------------------------------------------------------
# CONCEPT 1: CLASSES AND OBJECTS
# -------------------------------------------------------------

# Exercise 1: Simple Class Definition
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def get_info(self):
        return f"'{self.title}' by {self.author}"

# Exercise 2: Object Instantiation
book1 = Book("Python Basics", "John Doe")
print("Exercise 1 & 2 Output:", book1.get_info())


# -------------------------------------------------------------
# CONCEPT 2: INHERITANCE
# -------------------------------------------------------------

# Exercise 3: Single Inheritance (Base Class)
class Member:
    def __init__(self, name, member_id):
        self.name = name
        self.member_id = member_id

    def display(self):
        return f"Member: {self.name} (ID: {self.member_id})"

# Exercise 4: Child Class extending Parent Class
class PremiumMember(Member):
    def __init__(self, name, member_id, fine_discount):
        super().__init__(name, member_id)
        self.fine_discount = fine_discount  # Percentage discount on fines

    # Overriding parent method
    def display(self):
        return f"Premium Member: {self.name} (ID: {self.member_id}) - {self.fine_discount}% Fine Discount"

mem1 = Member("Iqra", "M101")
mem2 = PremiumMember("Ali", "P202", 50)
print("Exercise 3 & 4 Output:", mem1.display(), "||", mem2.display())


# -------------------------------------------------------------
# CONCEPT 3: ENCAPSULATION
# -------------------------------------------------------------

# Exercise 5: Private Attributes (Hiding Data)
class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance  # Private attribute double underscore

    # Exercise 6: Getter Method
    def get_balance(self):
        return self.__balance

    # Exercise 7: Setter Method with Validation
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            return True
        return False

account = BankAccount("farheen", 1000)
account.deposit(500)
print("Exercise 5, 6, 7 Output: Balance for", account.owner, "is", account.get_balance())


# -------------------------------------------------------------
# CONCEPT 4: COMPOSITION
# -------------------------------------------------------------

# Exercise 8: Part Component Class
class Engine:
    def __init__(self, horsepower):
        self.horsepower = horsepower

    def start(self):
        return "Engine starting with rumble..."

# Exercise 9: Main Class containing Component Class (Composition)
class Car:
    def __init__(self, model, horsepower):
        self.model = model
        self.engine = Engine(horsepower)  # Car HAS AN Engine

    def drive(self):
        return f"{self.model} is ready. {self.engine.start()}"

my_car = Car("Sedan", 150)
print("Exercise 8 & 9 Output:", my_car.drive())


# -------------------------------------------------------------
# CONCEPT 5: POLYMORPHISM
# -------------------------------------------------------------

# Exercise 10: Polymorphic Behavior
class CatalogItem:
    def search_match(self, query):
        pass

class TextBook(CatalogItem):
    def search_match(self, query):
        return f"Searching textbook titles for '{query}'"

class Magazine(CatalogItem):
    def search_match(self, query):
        return f"Searching magazine issues for '{query}'"

# Testing polymorphism through a loop
items = [TextBook(), Magazine()]
print("Exercise 10 Output:")
for item in items:
    print("  ->", item.search_match("Python OOP"))