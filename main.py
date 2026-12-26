from models import Book, Magazine, DVD, Member

book = Book("Python 101", 1, "A. Rao")
magazine = Magazine("Tech Today", 2, 42)
dvd = DVD("Interstellar", 3, 169)

alice = Member("Alice", 101)
bob = Member("Bob", 102, max_items=1)

# 1. Borrowing with error handling (already borrowed)
try:
    alice.borrow(book)
    print("Alice borrowed:", book.describe())
    bob.borrow(book)  # should fail: already borrowed
except ValueError as e:
    print("Could not borrow:", e)

# 2. Borrow-limit error and not-borrowed error
try:
    bob.borrow(magazine)
    print("Bob borrowed:", magazine.describe())
    bob.borrow(dvd)  # should fail: Bob's limit is 1
except ValueError as e:
    print("Could not borrow:", e)

try:
    alice.return_item(dvd, days_late=2)  # should fail: not borrowed by Alice
except ValueError as e:
    print("Could not return:", e)

# Valid return with late fee
fee = bob.return_item(magazine, days_late=2)
print(f"Bob returned '{magazine.title}' (late fee: Rs {fee})")
print("Alice's borrowed titles:", alice.borrowed_titles())

# 3. Polymorphism: one loop, no type checks
items = [book, magazine, dvd]
for item in items:
    print(item.describe(), "-> late fee for 3 days: Rs", item.late_fee(3))

# 4. Encapsulation check
try:
    print(book.__available)
except AttributeError as e:
    print("Direct access blocked:", e)

print("Book available (via method):", book.is_available())
print("Magazine available (via method):", magazine.is_available())

# 5. Class attribute shared by all objects
print("Total items created:", Book.total_items)