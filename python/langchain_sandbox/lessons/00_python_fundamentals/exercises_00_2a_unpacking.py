"""EXERCISE SET 00.2a -- UNPACKING. Read Part A of 00_2_unpacking_and_comprehensions.md first.

14 tasks. Replace each `raise NotImplementedError` (or the TODO line) with real code.

    uv run python lessons/00_python_fundamentals/exercises_00_2a_unpacking.py

Stops at the first failure. Fix, re-run, repeat, until "ALL PASSED".

Rule for this set: NO INDEXING. No `pair[0]`, no `row[1]`, no slicing.
Every task is solvable by unpacking, and forcing yourself off `[0]` is the point.
"""

# --------------------------------------------------------------------------
# 1. Basic. Unpack the pair into two names.
# --------------------------------------------------------------------------
pair = ("GET", "/health")
method, path = None, None  # TODO: replace this line
assert method == "GET" and path == "/health"
print("1 ok")


# --------------------------------------------------------------------------
# 2. The right side can be ANY iterable, not just a tuple.
#    Unpack this 3-character string into three names.
# --------------------------------------------------------------------------
three_chars = "abc"
c1, c2, c3 = None, None, None  # TODO
assert (c1, c2, c3) == ("a", "b", "c")
print("2 ok")


# --------------------------------------------------------------------------
# 3. The swap. One line, no temporary variable.
# --------------------------------------------------------------------------
left, right = "L", "R"
# TODO: swap them in one line
assert (left, right) == ("R", "L")
print("3 ok")


# --------------------------------------------------------------------------
# 4. Star unpacking -- head and tail.
# --------------------------------------------------------------------------
def head_tail(items):
    """Return (first_item, list_of_the_rest)."""
    raise NotImplementedError("task 4")


assert head_tail([1, 2, 3]) == (1, [2, 3])
assert head_tail([1]) == (1, []), "task 4: the rest is an empty LIST, not an error"
print("4 ok")


# --------------------------------------------------------------------------
# 5. Star on the left -- everything but the last.
# --------------------------------------------------------------------------
def init_last(items):
    """Return (list_of_all_but_last, last_item)."""
    raise NotImplementedError("task 5")


assert init_last([1, 2, 3]) == ([1, 2], 3)
assert init_last(["only"]) == ([], "only")
print("5 ok")


# --------------------------------------------------------------------------
# 6. Star in the MIDDLE -- something JS cannot do.
#    Split "GET /users HTTP/1.1 extra stuff" style input.
# --------------------------------------------------------------------------
def first_middle_last(items):
    """Return (first, list_of_middle, last)."""
    raise NotImplementedError("task 6")


assert first_middle_last([1, 2, 3, 4, 5]) == (1, [2, 3, 4], 5)
assert first_middle_last([1, 2]) == (1, [], 2)
print("6 ok")


# --------------------------------------------------------------------------
# 7. Nested unpacking. The pattern on the left can have structure.
#    Do it in ONE assignment statement.
# --------------------------------------------------------------------------
record = ("kamen", (1990, 7))
name, year, month = None, None, None  # TODO: one statement, nested pattern
assert (name, year, month) == ("kamen", 1990, 7)
print("7 ok")


# --------------------------------------------------------------------------
# 8. Unpacking in a for loop. Sum every pair's second element.
#    No indexing.
# --------------------------------------------------------------------------
def sum_seconds(pairs):
    raise NotImplementedError("task 8")


assert sum_seconds([("a", 1), ("b", 2), ("c", 3)]) == 6
assert sum_seconds([]) == 0
print("8 ok")


# --------------------------------------------------------------------------
# 9. enumerate. Return ["0:a", "1:b", ...] -- no manual counter, no indexing.
# --------------------------------------------------------------------------
def numbered(items):
    raise NotImplementedError("task 9")


assert numbered(["a", "b"]) == ["0:a", "1:b"]
assert numbered([]) == []
print("9 ok")


# --------------------------------------------------------------------------
# 10. enumerate with a start offset. Same, but 1-based.
#     (Hint: enumerate takes a second argument.)
# --------------------------------------------------------------------------
def numbered_from_one(items):
    raise NotImplementedError("task 10")


assert numbered_from_one(["a", "b"]) == ["1:a", "2:b"]
print("10 ok")


# --------------------------------------------------------------------------
# 11. zip. Walk two lists in lockstep, return "name=score" strings.
# --------------------------------------------------------------------------
def pair_up(names, scores):
    raise NotImplementedError("task 11")


assert pair_up(["a", "b"], [1, 2]) == ["a=1", "b=2"]
assert pair_up(["a", "b"], [1]) == ["a=1"], "task 11: zip stops at the shortest"
print("11 ok")


# --------------------------------------------------------------------------
# 12. Multiple return values are just a tuple.
#     Return the min and the max in one return statement.
# --------------------------------------------------------------------------
def bounds(numbers):
    raise NotImplementedError("task 12")


lo, hi = bounds([3, 1, 4, 1, 5])
assert (lo, hi) == (1, 5)
assert isinstance(bounds([1, 2]), tuple), "task 12: it really is one tuple"
print("12 ok")


# --------------------------------------------------------------------------
# 13. Merging with * and ** in LITERALS (not function calls).
#     Build a merged list and a merged dict. Later keys win.
# --------------------------------------------------------------------------
a_list, b_list = [1, 2], [3, 4]
a_dict, b_dict = {"x": 1, "y": 2}, {"y": 99, "z": 3}

merged_list = None  # TODO: one expression using *
merged_dict = None  # TODO: one expression using **

assert merged_list == [1, 2, 3, 4]
assert merged_dict == {"x": 1, "y": 99, "z": 3}
assert a_dict == {"x": 1, "y": 2}, "task 13: the originals must not be modified"
print("13 ok")


# --------------------------------------------------------------------------
# 14. Putting it together, no indexing anywhere.
#     Given (method, path, headers_dict), return a list of
#     "1. Method: GET" style lines -- 1-based, key.title()'d headers after it.
#     Expected shape is in the assert; read it carefully before starting.
# --------------------------------------------------------------------------
def describe(request):
    raise NotImplementedError("task 14")


assert describe(("GET", "/health", {"accept": "json", "host": "localhost"})) == [
    "1. Method: GET",
    "2. Path: /health",
    "3. Accept: json",
    "4. Host: localhost",
]
print("14 ok")


print("\nALL PASSED -- unpacking done. Now 00_2b, comprehensions.")
