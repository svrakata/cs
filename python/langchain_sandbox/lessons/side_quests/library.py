from dataclasses import dataclass, field

"""SIDE QUEST — Library domain: classes, type hints, and logic.

You've been USING classes already — every Pydantic model (Settings, ChatRequest)
is a class. This is the raw mechanism underneath them: plain Python classes.

PRIMER — the four things you need:
  1. `class Book:` defines a new type.
  2. `def __init__(self, ...)` is the constructor — it runs when you write Book(...).
     `self` is the instance being built; `self.title = title` stores an attribute on it.
  3. A method is a function inside the class whose first parameter is `self`
     (that's how it gets a handle on the instance it was called on).
  4. `__repr__` is a "dunder" (double-underscore) method — it defines how the
     object prints. Others you may meet: `__eq__`, `__len__`, `__str__`.

Add type hints as you go (e.g. `def __init__(self, title: str, ...)` ) — good practice,
even though Python won't enforce them.

Replace each `raise NotImplementedError`. Run:
    uv run python lessons/side_quests/library.py
It stops at the first failed assert. Fix, re-run, until "ALL PASSED".
"""

# ---------------------------------------------------------------------------
# STRETCH (optional, no asserts) — once the above passes, try these:
#  A. Rewrite `Book` as a @dataclass:
#         from dataclasses import dataclass, field
#         @dataclass
#         class Book:
#             title: str
#             author: str
#             total_copies: int
#     A @dataclass auto-generates __init__ and __repr__ from the typed fields —
#     it's Python's idiomatic tool for exactly this "data entity" job. Notice how
#     much boilerplate it removes. (You'd handle available_copies with a default.)
#  B. Add a `Member.__repr__`.
#  C. Make `borrow` also reject an unknown member_id or isbn with a clear error.
# ---------------------------------------------------------------------------

@dataclass
class Book:
    # TASK 1 — __init__(self, title, author, copies):
    #   store self.title, self.author, self.total_copies,
    #   and self.available_copies (starts equal to copies).

    title: str
    author: str
    total_copies: int

    def __post_init__(self):
        self.available_copies = self.total_copies

    # TASK 2 — is_available(self) -> bool : True when available_copies > 0
    def is_available(self):
        return self.available_copies > 0

    # TASK 3 — __repr__(self) -> str : EXACTLY  "Book('<title>' by <author>, <avail>/<total>)"
    #   e.g. Book('Dune' by Herbert, 3/3)
    def __repr__(self):
        return f"Book({self.title!r} by {self.author}, {self.available_copies}/{self.total_copies})"


b = Book("Dune", "Herbert", 3)
assert b.title == "Dune"
assert b.author == "Herbert"
assert b.total_copies == 3
assert b.available_copies == 3
print("1 ok")

assert b.is_available() is True
b.available_copies = 0
assert b.is_available() is False
b.available_copies = 3
print("2 ok")

assert repr(b) == "Book('Dune' by Herbert, 3/3)", f"got {repr(b)!r}"
print("3 ok")


class Member:
    # TASK 4 — __init__(self, member_id, name):
    #   store self.member_id, self.name, and self.borrowed (an empty list of ISBN strings).
    def __init__(self, member_id: str, name: str):
        self.member_id = member_id
        self.name = name
        self.borrowed = []


m = Member("m1", "Kamen")
assert m.member_id == "m1"
assert m.name == "Kamen"
assert m.borrowed == []
print("4 ok")


class Library:
    # TASK 5 — __init__(self):
    #   self.books   : dict mapping isbn (str) -> Book
    #   self.members : dict mapping member_id (str) -> Member
    def __init__(self):
        self.books = {}
        self.members = {}

    # TASK 5 — add_book(self, isbn, book): store the book under its isbn
    def add_book(self, isbn: str, book: Book):
        self.books[isbn] = book

    # TASK 5 — register_member(self, member): store the member under its member_id
    def register_member(self, member: Member):
        self.members[member.member_id] = member

    # helpers
    def get_book(self, isbn: str) -> Book:
        if not isbn in self.books:
            raise ValueError(f"no book with ISBN {isbn}")
        return self.books[isbn]

    def get_member(self, member_id: str) -> Member:
        if not member_id in self.members:
            raise ValueError(f"no member with ID {member_id}")
        return self.members[member_id]

    # TASK 6 — borrow(self, member_id, isbn):
    #   look up the book by isbn. If it is NOT available, raise ValueError.
    #   Otherwise: decrement its available_copies, and append the isbn to that
    #   member's `borrowed` list.
    def borrow(self, member_id: str, isbn: str):
        book: Book = self.get_book(isbn)
        member: Member = self.get_member(member_id)

        if not book.is_available():
            raise ValueError(f"{book.title} is not available.")

        if book.is_available():
            book.available_copies -= 1

        member.borrowed.append(isbn)

    # TASK 7 — return_book(self, member_id, isbn):
    #   increment the book's available_copies, and remove the isbn from the
    #   member's `borrowed` list.
    def return_book(self, member_id, isbn):
        book: Book = self.get_book(isbn)
        member: Member = self.get_member(member_id)

        book.available_copies += 1
        member.borrowed.remove(isbn)

    # TASK 8 — available_titles(self) -> list[str]:
    #   the titles of all books with available_copies > 0, sorted alphabetically.
    def available_titles(self):
        return sorted(b.title for b in self.books.values() if b.available_copies > 0)


lib = Library()
lib.add_book("111", Book("Dune", "Herbert", 2))
lib.add_book("222", Book("1984", "Orwell", 1))
lib.register_member(Member("m1", "Kamen"))
assert set(lib.books.keys()) == {"111", "222"}
assert "m1" in lib.members
print("5 ok")

lib.borrow("m1", "111")
assert lib.books["111"].available_copies == 1
assert lib.members["m1"].borrowed == ["111"]
print("6 ok")

lib.borrow("m1", "222")  # the only copy of 1984
assert lib.books["222"].available_copies == 0
try:
    lib.borrow("m1", "222")  # none left -> must raise
    raise AssertionError(
        "task 6: borrowing an unavailable book should raise ValueError"
    )
except ValueError:
    pass
print("6b ok")

lib.return_book("m1", "111")
assert lib.books["111"].available_copies == 2
assert lib.members["m1"].borrowed == ["222"]
print("7 ok")

assert lib.available_titles() == ["Dune"], f"got {lib.available_titles()}"
lib.return_book("m1", "222")
assert lib.available_titles() == ["1984", "Dune"], f"got {lib.available_titles()}"
print("8 ok")

print("\nALL PASSED — you modeled a domain with classes, methods, and logic.")


