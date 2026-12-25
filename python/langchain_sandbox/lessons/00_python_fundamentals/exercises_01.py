"""EXERCISE SET 01 -- the syntax that appeared in Lesson 01's code.

Every task has a `raise NotImplementedError` you replace with real code.
The asserts below each task check your work.

Run it:  uv run python lessons/00_python_fundamentals/exercises_01.py

It will stop at the first failure and tell you which task. Fix, re-run, repeat,
until you see "ALL PASSED". Read the traceback carefully every time -- learning to
read Python tracebacks is half of what this set is teaching.

Do not look at other solutions. Do come back to me the moment you are stuck for
more than ~10 minutes on one task; being stuck longer than that teaches nothing.
"""


# --------------------------------------------------------------------------
# 1. Basic function with a default argument.
#    Return a greeting: "hello, <name>" -- but if `loud` is true, uppercase it.
# --------------------------------------------------------------------------
def greet(name, loud=False):
    raise NotImplementedError("task 1")


assert greet("kamen") == "hello, kamen"
assert greet("kamen", loud=True) == "HELLO, KAMEN"
assert greet("kamen", True) == "HELLO, KAMEN"
print("1 ok")


# --------------------------------------------------------------------------
# 2. Keyword-only argument.
#    Same as above, but `loud` must ONLY be passable by keyword.
#    (Hint: a bare `*` in the signature.)
# --------------------------------------------------------------------------
def greet_strict(name, *, loud=False):
    raise NotImplementedError("task 2")


assert greet_strict("kamen", loud=True) == "HELLO, KAMEN"
try:
    greet_strict("kamen", True)
    raise AssertionError("task 2: positional `loud` should have been rejected")
except TypeError:
    pass
print("2 ok")


# --------------------------------------------------------------------------
# 3. **kwargs.
#    Return a query string from arbitrary keyword args, sorted by key.
#    build_query(b=2, a=1) -> "a=1&b=2"    build_query() -> ""
# --------------------------------------------------------------------------
def build_query(**kwargs):
    raise NotImplementedError("task 3")


assert build_query(b=2, a=1) == "a=1&b=2"
assert build_query(q="hello", limit=10) == "limit=10&q=hello"
assert build_query() == ""
print("3 ok")


# --------------------------------------------------------------------------
# 4. List comprehension.
#    Given a list of route paths, return only those starting with "/api",
#    with the "/api" prefix stripped off.
#    (Hint: str.startswith, and slicing or str.removeprefix)
# --------------------------------------------------------------------------
def api_routes(paths):
    raise NotImplementedError("task 4")


assert api_routes(["/api/users", "/health", "/api/docs"]) == ["/users", "/docs"]
assert api_routes(["/health"]) == []
print("4 ok")


# --------------------------------------------------------------------------
# 5. Dict comprehension with a filter -- the exact shape from raw_asgi.py.
#    Pick only the requested keys out of a dict, skipping ones that are absent.
# --------------------------------------------------------------------------
def pick(d, keys):
    raise NotImplementedError("task 5")


assert pick({"a": 1, "b": 2, "c": 3}, ["a", "c"]) == {"a": 1, "c": 3}
assert pick({"a": 1}, ["a", "zzz"]) == {"a": 1}
assert pick({}, ["a"]) == {}
print("5 ok")


# --------------------------------------------------------------------------
# 6. Type hints. Add them to this function: takes a list of strings and an int,
#    returns a list of strings. The body already works -- only the SIGNATURE
#    changes. Nothing enforces this at runtime; it is for humans and for FastAPI.
# --------------------------------------------------------------------------
def truncate_all(items, limit):
    return [item[:limit] for item in items]


import inspect  # noqa: E402

_hints = inspect.get_annotations(truncate_all)
assert _hints, "task 6: no annotations found on truncate_all"
assert set(_hints) == {"items", "limit", "return"}, f"task 6: got {set(_hints)}"
assert _hints["limit"] is int, "task 6: `limit` should be annotated int"
print("6 ok")


# --------------------------------------------------------------------------
# 7. Write a decorator.
#    `@counted` should make a function remember how many times it was called,
#    exposed as an attribute `.calls` on the wrapped function.
#    (Hint: define wrapper, set wrapper.calls = 0, increment inside, return wrapper.
#     You will need `*args, **kwargs` so it works on any function.)
# --------------------------------------------------------------------------
def counted(fn):
    raise NotImplementedError("task 7")


@counted
def ping(x):
    return x


assert ping.calls == 0
ping(1)
ping(2)
assert ping.calls == 2, f"task 7: expected 2, got {ping.calls}"
assert ping(9) == 9, "task 7: the wrapper must still return the original result"
print("7 ok")


# --------------------------------------------------------------------------
# 8. A generator.
#    Yield the given text one chunk of `size` characters at a time.
#    This is literally how we will stream LLM output later.
# --------------------------------------------------------------------------
def chunks(text, size):
    raise NotImplementedError("task 8")


assert list(chunks("hello world", 4)) == ["hell", "o wo", "rld"]
assert inspect.isgenerator(chunks("abc", 1)), "task 8: must be a generator (use yield)"
print("8 ok")


print("\nALL PASSED")
