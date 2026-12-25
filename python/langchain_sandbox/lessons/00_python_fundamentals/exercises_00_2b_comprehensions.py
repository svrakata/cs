"""EXERCISE SET 00.2b -- COMPREHENSIONS. Read Part B of 00_2_unpacking_and_comprehensions.md.

16 tasks. Do 00_2a first -- several of these need unpacking.

    uv run python lessons/00_python_fundamentals/exercises_00_2b_comprehensions.py

Rule for this set: every task must be ONE comprehension (or genexpr). No append loops.
That constraint is artificial and I know it -- in real code a loop is often better. Here
the point is fluency, so you have to reach for the comprehension until it stops being weird.

If one confuses you: write the equivalent for-loop as a comment above it FIRST, then collapse
it. That desugaring habit is the actual skill this set teaches.
"""

import inspect

# --------------------------------------------------------------------------
# 1. map. Double every number.
# --------------------------------------------------------------------------
def doubled(xs):
    raise NotImplementedError("task 1")


assert doubled([1, 2, 3]) == [2, 4, 6]
assert doubled([]) == []
print("1 ok")


# --------------------------------------------------------------------------
# 2. filter. Keep only positives. (Trailing `if`, no `else`.)
# --------------------------------------------------------------------------
def positives(xs):
    raise NotImplementedError("task 2")


assert positives([1, -2, 3, 0]) == [1, 3]
print("2 ok")


# --------------------------------------------------------------------------
# 3. filter AND map together, one pass.
#    Square the even numbers, drop the odd ones.
# --------------------------------------------------------------------------
def even_squares(xs):
    raise NotImplementedError("task 3")


assert even_squares([1, 2, 3, 4]) == [4, 16]
print("3 ok")


# --------------------------------------------------------------------------
# 4. THE OTHER `if`. Leading `if`, with `else` -- a transform, not a filter.
#    Replace negatives with 0. The output must be the SAME LENGTH as the input.
# --------------------------------------------------------------------------
def floor_at_zero(xs):
    raise NotImplementedError("task 4")


assert floor_at_zero([1, -2, 3]) == [1, 0, 3]
assert len(floor_at_zero([-1, -1])) == 2, "task 4: same length -- this is not a filter"
print("4 ok")


# --------------------------------------------------------------------------
# 5. Both `if`s in one comprehension.
#    Of the EVEN numbers only, keep them if >10 else use 0.
# --------------------------------------------------------------------------
def clamp_evens(xs):
    raise NotImplementedError("task 5")


assert clamp_evens([1, 2, 12, 13, 20]) == [0, 12, 20]
print("5 ok")


# --------------------------------------------------------------------------
# 6. Set comprehension. Unique lengths of the words. (Braces, no colon.)
# --------------------------------------------------------------------------
def unique_lengths(words):
    raise NotImplementedError("task 6")


assert unique_lengths(["ab", "cd", "efg"]) == {2, 3}
assert isinstance(unique_lengths(["a"]), set), "task 6: must be a set"
print("6 ok")


# --------------------------------------------------------------------------
# 7. Dict comprehension. word -> its length.
# --------------------------------------------------------------------------
def length_map(words):
    raise NotImplementedError("task 7")


assert length_map(["ab", "xyz"]) == {"ab": 2, "xyz": 3}
print("7 ok")


# --------------------------------------------------------------------------
# 8. Dict comprehension over an EXISTING dict -- needs .items() and unpacking.
#    Uppercase every key, keep values.
# --------------------------------------------------------------------------
def upper_keys(d):
    raise NotImplementedError("task 8")


assert upper_keys({"a": 1, "b": 2}) == {"A": 1, "B": 2}
print("8 ok")


# --------------------------------------------------------------------------
# 9. Dict comprehension with a filter -- the raw_asgi.py line, again, by hand.
# --------------------------------------------------------------------------
def pick(d, keys):
    raise NotImplementedError("task 9")


assert pick({"a": 1, "b": 2, "c": 3}, ["a", "c"]) == {"a": 1, "c": 3}
assert pick({"a": 1}, ["a", "zzz"]) == {"a": 1}
print("9 ok")


# --------------------------------------------------------------------------
# 10. Invert a dict: value -> key.
# --------------------------------------------------------------------------
def invert(d):
    raise NotImplementedError("task 10")


assert invert({"a": 1, "b": 2}) == {1: "a", 2: "b"}
print("10 ok")


# --------------------------------------------------------------------------
# 11. GENERATOR EXPRESSION. Return the genexpr itself, do NOT build a list.
#     (Hint: parentheses instead of brackets.)
# --------------------------------------------------------------------------
def lazy_doubles(xs):
    raise NotImplementedError("task 11")


g = lazy_doubles([1, 2, 3])
assert inspect.isgenerator(g), "task 11: must be a generator, not a list"
assert list(g) == [2, 4, 6]
assert list(g) == [], "task 11: a generator is exhausted after one pass -- note this!"
print("11 ok")


# --------------------------------------------------------------------------
# 12. Feed a genexpr straight into a function. One expression, no brackets.
#     Total length of all words.
# --------------------------------------------------------------------------
def total_length(words):
    raise NotImplementedError("task 12")


assert total_length(["ab", "cde"]) == 5
assert total_length([]) == 0
print("12 ok")


# --------------------------------------------------------------------------
# 13. Short-circuiting. Is ANY word longer than n?
#     Use any() with a genexpr -- one expression.
# --------------------------------------------------------------------------
def has_long_word(words, n):
    raise NotImplementedError("task 13")


assert has_long_word(["ab", "cdefg"], 3) is True
assert has_long_word(["ab"], 3) is False
assert has_long_word([], 3) is False
print("13 ok")


# --------------------------------------------------------------------------
# 14. NESTED LOOPS -- flatten. Two `for` clauses, left to right.
# --------------------------------------------------------------------------
def flatten(grid):
    raise NotImplementedError("task 14")


assert flatten([[1, 2], [3, 4]]) == [1, 2, 3, 4]
assert flatten([[1], [], [2]]) == [1, 2]
print("14 ok")


# --------------------------------------------------------------------------
# 15. NESTED COMPREHENSION -- different thing. Keep the shape, double each cell.
# --------------------------------------------------------------------------
def double_grid(grid):
    raise NotImplementedError("task 15")


assert double_grid([[1, 2], [3]]) == [[2, 4], [6]]
print("15 ok")


# --------------------------------------------------------------------------
# 16. Everything at once. Build the query string from 00.1's task 5,
#     but as ONE expression: sorted, "k=v", joined by "&", skipping None values.
# --------------------------------------------------------------------------
def query_string(params):
    raise NotImplementedError("task 16")


assert query_string({"b": 2, "a": 1}) == "a=1&b=2"
assert query_string({"a": 1, "skip": None}) == "a=1"
assert query_string({}) == ""
print("16 ok")


print("\nALL PASSED")
print("Now go back to task 5 and 14 and write the plain for-loop version underneath each.")
print("If the loop is clearer to you, that is a legitimate finding -- tell me.")
