# 00.2 — Unpacking and comprehensions

Two mechanisms. Not two hundred idioms. Each one is a single rule that shows up in a dozen
places, which is exactly why they look like unrelated trivia until you see the rule.

---

# Part A — Unpacking

## The rule

**Put a pattern on the left of `=`, put any iterable on the right. Python walks them together.**

```python
a, b = (1, 2)          # a=1  b=2
a, b = [1, 2]          # works -- lists too
a, b = "xy"            # works -- strings are iterable
a, b = range(2)        # works -- any iterable at all
```

The right side does not have to be a tuple. Nothing about this is tuple-specific; that's just
the most common case. If the shapes don't match you get an error that says so:

```python
a, b = (1, 2, 3)       # ValueError: too many values to unpack (expected 2)
a, b, c = (1, 2)       # ValueError: not enough values to unpack (expected 3, got 2)
```

## The star soaks up the leftovers

Exactly **one** starred name is allowed, and it always becomes a `list` — even when empty.

```python
first, *rest  = [1, 2, 3, 4]     # first=1        rest=[2, 3, 4]
*init, last   = [1, 2, 3, 4]     # init=[1, 2, 3] last=4
a, *mid, z    = [1, 2, 3, 4]     # a=1  mid=[2,3] z=4
a, *none      = [1]              # a=1  none=[]     <- empty list, not an error
```

This is JS's `const [first, ...rest] = arr` — you already know the concept. Python's version
also works in the middle, which JS's does not.

## The free swap

```python
a, b = b, a
```

The right side builds a tuple `(b, a)` *first*, then unpacks it. No temp variable, and it's
why you'll never see a three-line swap in Python.

## Nesting

The pattern can have structure:

```python
name, (x, y) = "origin", (0, 0)
```

## Where it shows up

This is the part that makes it click — it is **one mechanism**, not five features:

```python
for key, value in d.items():        # each item is a 2-tuple, unpacked per iteration
for i, item in enumerate(items):    # enumerate yields (index, item)
for a, b in zip(xs, ys):            # zip yields pairs

def stats(xs):
    return min(xs), max(xs)         # returns ONE tuple
low, high = stats([3, 1, 2])        # ...unpacked at the call site

f(*args, **kwargs)                  # the call-site spreading from 00.1 -- same idea
```

Python has no "multiple return values." `return a, b` builds a tuple and the caller unpacks it.

## `enumerate` and `zip`

Two functions worth knowing cold, because they delete the loop patterns you'd write in JS:

```python
for i, item in enumerate(items):          # instead of a manual counter
for i, item in enumerate(items, start=1): # 1-based when you want it
for name, score in zip(names, scores):    # walk two lists in lockstep
```

`zip` stops at the shortest input. Use `zip(a, b, strict=True)` to raise instead — usually what
you want, since silent truncation hides bugs.

## Throwaway names

`_` is a convention, not syntax — it's an ordinary variable everyone agrees to ignore:

```python
_, value = pair            # "I only want the second one"
for _ in range(3):         # "repeat 3 times, index unused"
```

---

# Part B — Comprehensions

## The rule

A comprehension is **a `for` loop that builds a collection**, with the output expression moved
to the front. That's the whole thing. Every comprehension desugars mechanically:

```python
result = [EXPR for VAR in ITER if COND]
```
is exactly
```python
result = []
for VAR in ITER:
    if COND:
        result.append(EXPR)
```

**When a comprehension confuses you, write the loop underneath it.** They are the same code.
Do that on paper for the first fifty you meet and they stop being cryptic.

## The four flavours

Only the brackets change:

```python
[x * 2 for x in xs]          # list
{x * 2 for x in xs}          # set        (no colon)
{k: v * 2 for k, v in d}     # dict       (colon)
(x * 2 for x in xs)          # GENERATOR  -- lazy, see below
```

Note `{}` means set *or* dict depending on the colon. That's what tripped you on q02 of the
diagnostic — your filter logic was right, you just wrote set syntax.

## The generator expression is the important one

```python
sum(x * 2 for x in xs)       # no brackets needed when it is the only argument
```

It computes nothing up front and holds no list in memory — it yields one item at a time as
something consumes it. Same laziness you got backwards in q07. This is why `sum(...)`,
`any(...)`, `"".join(...)` compose so well, and why they can short-circuit.

Rule of thumb: if you're feeding the result straight into a function, use a genexpr. If you
need to keep it, index it, or loop over it twice, use a list comp.

## The two `if`s — read this twice

The single most common comprehension confusion. **Position changes the meaning:**

```python
[x for x in xs if x > 0]           # FILTER    -- if AFTER the for, no else. Drops items.
[x if x > 0 else 0 for x in xs]    # TRANSFORM -- if BEFORE the for, needs else. Keeps all.
```

The first can return fewer items than it got. The second always returns the same count.
The tell: **a trailing `if` filters; a leading `if` must have an `else` and is a ternary.**

You can use both at once, and now you can read it:

```python
[x if x > 10 else 0 for x in xs if x % 2 == 0]
#  └──── transform ────┘           └─ filter ─┘
```

## Nested loops vs nested comprehensions

Two different things that look similar.

**Multiple `for` clauses = nested loops.** They read **left to right, outermost first** —
the same order you'd write the loops. Only the output expression is moved to the front:

```python
[x for row in grid for x in row]        # flatten
# for row in grid:
#     for x in row:
#         append(x)
```

**A comprehension inside a comprehension** builds nested structure:

```python
[[x * 2 for x in row] for row in grid]  # a new grid, same shape
```

## Coming from JS

| JS | Python |
|---|---|
| `xs.map(x => x * 2)` | `[x * 2 for x in xs]` |
| `xs.filter(x => x > 0)` | `[x for x in xs if x > 0]` |
| `xs.filter(f).map(g)` | `[g(x) for x in xs if f(x)]` |
| `Object.entries(o).map(...)` | `[... for k, v in o.items()]` |
| `Object.fromEntries(pairs)` | `dict(pairs)` or `{k: v for k, v in pairs}` |
| `arr.flat()` | `[x for row in grid for x in row]` |

Note the third row: JS needs two passes and two closures; the comprehension does filter and
map in one, and **reads in the opposite order from the JS chain** — output first, source
second, condition last. That inversion is most of why it feels alien. It's deliberate: it
mirrors set-builder notation from maths, `{ x² | x ∈ S, x > 0 }`.

## When NOT to use one

Comprehensions are for **building a collection**. If you're not building one, use a loop:

```python
[print(x) for x in xs]        # WRONG -- builds a list of Nones just to throw it away
for x in xs: print(x)         # right
```

And if it doesn't fit one readable line, or needs more than two `for`/`if` clauses, write the
loop. Nobody scores points for compression.

---

## Your tasks

Two sets, ~30 tasks. Do them in order — B assumes A.

```bash
uv run python lessons/00_python_fundamentals/exercises_00_2a_unpacking.py
uv run python lessons/00_python_fundamentals/exercises_00_2b_comprehensions.py
```

## Docs

- Tutorial: unpacking argument lists & tuples — <https://docs.python.org/3/tutorial/controlflow.html#unpacking-argument-lists>
- Tutorial: list comprehensions — <https://docs.python.org/3/tutorial/datastructures.html#list-comprehensions>
- `enumerate` — <https://docs.python.org/3/library/functions.html#enumerate>
- `zip` — <https://docs.python.org/3/library/functions.html#zip>
- PEP 572 is *not* needed yet; ignore the walrus operator for now.
