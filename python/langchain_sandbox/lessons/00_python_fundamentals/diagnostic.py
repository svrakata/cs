"""DIAGNOSTIC -- do this BEFORE any exercises.

How to use it:
  1. Read each block. Write your prediction in the `# PREDICT:` comment. Guessing is fine.
     "no idea" is a valid and useful prediction -- write that.
  2. Only then run:  uv run python lessons/00_python_fundamentals/diagnostic.py
  3. Tell me which ones you got wrong or guessed at. That is the whole point --
     it tells us exactly which topics to drill and which to skip.

Do NOT look things up while predicting. A wrong prediction is worth more than a
right lookup, because it shows us where your mental model differs from reality.
"""


def q01():
    """Unpacking with a star."""
    first, *rest = [10, 20, 30, 40]
    # PREDICT: "q01", "10", "20,30,40"
    print("q01:", first, rest)


def q02():
    """A dict comprehension with a filter -- the line I unfairly threw at you."""
    scope = {"type": "http", "path": "/health"}
    keys = ("type", "method", "path")
    result = {k: scope[k] for k in keys if k in scope}
    # PREDICT: -> this one is exactly why 00 part of the lesson started -> ok, here is my prediction: {"type", "path"} -> if this is a correct answer that doesnt mean i dont need to exerice or understand it further
    print("q02:", result)


def q03():
    """f-string conversions."""
    name = "health"
    # PREDICT (note the difference between the two): no idea -> my guess is this is reversing the string
    print(f"q03: {name} vs {name!r}")


def q04():
    """*args and **kwargs."""

    def show(a, *args, **kwargs):
        print("q04:", a, args, kwargs) 

    # PREDICT: "1", "1,2,3,4,5", "1,2,3,{x: 4},{y: 5}"
    show(1, 2, 3, x=4, y=5)


def q05():
    """Keyword-only arguments -- the bare * in the signature."""

    def make(name, *, debug=False):
        return f"{name}/{debug}"

    # PREDICT: does this line work, or raise? If it raises, what kind of error? -> well it doesnt throw if this * arg is wildcard shit -> so all type is ok there boolean as well 3rd arg is optional 
    try:
        print("q05:", make("app", True))
    except TypeError as e:
        print("q05: TypeError ->", e)


def q06():
    """What does @ actually do? A decorator is just a function taking a function."""

    def shout(fn):
        def wrapper():
            return fn().upper()

        return wrapper

    @shout
    def greet():
        return "hello"

    # PREDICT: what prints, and what IS `greet` now? -> prints "HELLO" -> no idea about the __name__ what i understand is that shout(fn) -> that fn is greet 
    print("q06:", greet(), type(greet).__name__)


def q07():
    """Generators are lazy."""

    def counter():
        print("   (generator body started)")
        for i in range(3):
            yield i

    gen = counter()
    # PREDICT: has "(generator body started)" printed yet, at this point? -> print yes the print statement before the yield nothing yielded tho -> no next; no idea what the list gen will do 
    print("q07: created the generator, now consuming it")
    print("q07:", list(gen))


def q08():
    """Mutable default argument. A classic."""

    def add(item, target=[]):
        target.append(item)
        return target

    # PREDICT: what are the two printed lists? -> ["a"],["b"]
    print("q08:", add("a"), add("b"))


def q09():
    """Names are labels on objects, not boxes holding values."""
    a = [1, 2, 3]
    b = a
    c = a[:]
    b.append(4)
    # PREDICT: all three. [1,2,3,4],[1,2,3,4],[1,2,3,4] 
    print("q09:", a, b, c)


def q10():
    """Truthiness."""
    values = [0, "", [], {}, None, "0", [0]]
    # PREDICT: which of these are truthy? -> well not sure, i guess all you dont have type conversion like in js -> not sure 
    print("q10:", [v for v in values if v])


def q11():
    """A trailing comma changes the type."""
    x = (1)
    y = (1,)
    # PREDICT: the two type names. list no idea for the second
    print("q11:", type(x).__name__, type(y).__name__)


def q12():
    """Type hints at runtime."""

    def double(n: int) -> int:
        return n * 2

    # PREDICT: does passing a string raise, or not? What comes out? doesnt rise, python is weak typed -> prints "abab"
    print("q12:", double("ab"))


for fn in (q01, q02, q03, q04, q05, q06, q07, q08, q09, q10, q11, q12):
    fn()
