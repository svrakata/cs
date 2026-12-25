"""EXERCISE SET 00.1 -- function signatures.

Read 00_1_signatures.md first.

Replace each `raise NotImplementedError` with real code. The asserts underneath check it.

    uv run python lessons/00_python_fundamentals/exercises_00_1.py

Stops at the first failure. Fix, re-run, repeat, until "ALL PASSED".
Read every traceback in full. Ping me if stuck >10 min on one task.
"""

import inspect

# --------------------------------------------------------------------------
# 1. WARM-UP, NO CODE TO WRITE.
#    Predict what each call does, then read the answers in the asserts below.
#    This one is free -- it exists so the next nine have a reference to look at.
# --------------------------------------------------------------------------


def demo(a, b=2, *args, c, d=4, **kwargs):
    return {"a": a, "b": b, "args": args, "c": c, "d": d, "kwargs": kwargs}


assert demo(1, c=3) == {"a": 1, "b": 2, "args": (), "c": 3, "d": 4, "kwargs": {}}
assert demo(1, 9, 8, 7, c=3, d=6, z=0) == {
    "a": 1,
    "b": 9,
    "args": (8, 7),  # leftover positionals -> tuple
    "c": 3,
    "d": 6,
    "kwargs": {"z": 0},  # leftover keywords -> dict
}
# `c` is keyword-only AND required -- it sits after *args, so nothing can reach it positionally.
try:
    demo(1)
    raise AssertionError("task 1: demo(1) should fail -- `c` is required")
except TypeError as e:
    assert "c" in str(e), f"task 1: unexpected error {e}"
print("1 ok  (warm-up)")


# --------------------------------------------------------------------------
# 2. Make `timeout` and `retries` KEYWORD-ONLY.
#    `url` must still work positionally. Keep the same return value.
# --------------------------------------------------------------------------
def fetch(url, *, timeout=10, retries=3):
    return f"{url}|{timeout}|{retries}"


assert fetch("/a") == "/a|10|3"
assert fetch("/a", timeout=1, retries=0) == "/a|1|0"
try:
    fetch("/a", 1)
    raise AssertionError("task 2: positional `timeout` should have been rejected")
except TypeError:
    pass
print("2 ok")


# --------------------------------------------------------------------------
# 3. *args -- collect any number of positionals.
#    Return their sum. No arguments at all must return 0.
# --------------------------------------------------------------------------
def total(*args):
    if len(args) == 0:
        return 0;
    return sum(args);


assert total(1, 2, 3) == 6
assert total() == 0
assert total(5) == 5
print("3 ok")


# --------------------------------------------------------------------------
# 4. *args again, but note what `args` actually IS.
#    Return the TYPE NAME of the collected leftovers, e.g. "tuple" or "list".
# --------------------------------------------------------------------------
def kind_of_args(*args):
    return type(args).__name__


assert kind_of_args(1, 2) == "tuple"
assert kind_of_args() == "tuple", "task 4: it is that type even when empty"
print("4 ok")


# --------------------------------------------------------------------------
# 5. **kwargs -- collect keywords, return them sorted as "k=v" pairs joined by ",".
#    tag(b=2, a=1) -> "a=1,b=2"
# --------------------------------------------------------------------------
def tag(**kwargs):
    res = ""
    for key, value in kwargs.items():
        res += f"{key}={value},"
    return res


assert tag(b=2, a=1) == "a=1,b=2"
assert tag() == ""
print("5 ok")


# --------------------------------------------------------------------------
# 6. CALL-SITE SPREADING. Do not change `target`.
#    Call it using ONLY the two containers below -- no literals.
#    (Hint: the mirror trick. * spreads a sequence, ** spreads a dict.)
# --------------------------------------------------------------------------
def target(x, y, *, label):
    return f"{label}:{x + y}"


positional = (3, 4)
keyword = {"label": "sum"}


def call_target():
    target(*positional, **keyword)

assert call_target() == "sum:7"
print("6 ok")


# --------------------------------------------------------------------------
# 7. Both directions at once.
#    `relay` must accept ANY arguments and forward them unchanged to `fn`.
#    Collect on the left, spread on the right.
# --------------------------------------------------------------------------
def relay(fn, *args, **kwargs):
    fn(*args, **kwargs)


assert relay(target, 1, 2, label="hi") == "hi:3"
assert relay(total, 1, 2, 3) == 6
assert relay(tag, a=1) == "a=1"
print("7 ok")


# --------------------------------------------------------------------------
# 8. Positional-only. Make `value` positional-only so `clamp(value=5)` is rejected,
#    while `clamp(5)` and `clamp(5, low=1)` still work.
#    Body: return `low` if value is below it, otherwise value.
# --------------------------------------------------------------------------
def clamp(value,*, low=0):
    if value < low: 
        return low
    else:
        return value


assert clamp(5) == 5
assert clamp(-3) == 0
assert clamp(-3, low=1) == 1
try:
    clamp(value=5)
    raise AssertionError("task 8: `value` should be positional-only")
except TypeError:
    pass
print("8 ok")


# --------------------------------------------------------------------------
# 9. THE PASS-THROUGH DECORATOR. The important one.
#    `@logged` records every call into `calls` as (args, kwargs) tuples,
#    and still returns the original result. Must work on ANY signature.
# --------------------------------------------------------------------------
calls = []


def logged(fn):
    def wrapper(*args, **kwargs):
        fn(args, kwargs)
    return wrapper

@logged
def add(a, b, *, scale=1):
    return (a + b) * scale


assert add(1, 2) == 3
assert add(1, 2, scale=10) == 30
assert calls == [((1, 2), {}), ((1, 2), {"scale": 10})], f"task 9: got {calls}"
print("9 ok")


# --------------------------------------------------------------------------
# 10. INTROSPECTION -- how FastAPI reads your code.
#     Return a list of the names of every KEYWORD-ONLY parameter of `fn`.
#     (Hint: inspect.signature(fn).parameters is a dict of name -> Parameter.
#      Each Parameter has a `.kind`. Compare it to inspect.Parameter.KEYWORD_ONLY.)
# --------------------------------------------------------------------------
def keyword_only_names(fn):
    params = inspect.signature(fn).parameters.items()
    keyword_only = []
    for key, value in params:
        if value.kind == inspect.Parameter.KEYWORD_ONLY:
            keyword_only.append(value.name)
    return[keyword_only]

def sample(a, b=1, *args, c, d=2, **kwargs):
    pass

assert keyword_only_names(sample) == ["c", "d"]
assert keyword_only_names(total) == []
assert keyword_only_names(target) == ["label"]
print("10 ok")


print("\nALL PASSED")
print("\nNow re-read the demo() signature in task 1. It should read as plain English.")
