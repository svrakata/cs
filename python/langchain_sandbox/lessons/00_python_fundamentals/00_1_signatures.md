# 00.1 — Function signatures

The gap this fixes: you read the bare `*` in `def make(name, *, debug=False)` as a wildcard.
It isn't. Nothing in Python's signature syntax is a wildcard.

## The one idea

**A call site has exactly two channels.** Arguments arrive either *by position* or *by name*:

```python
f(1, 2)              # two positional
f(1, debug=True)     # one positional, one by name
```

A signature's entire job is to declare **which channel each parameter accepts**, and where
the leftovers go. Every symbol below is about routing between those two channels. Once you
see it that way, the zoo collapses into one rule.

## The parameter zoo

```python
def f(a, b=2, *args, c, d=4, **kwargs):
      │  │      │     │  │      │
      │  │      │     │  │      └─ collect leftover KEYWORD args into a dict
      │  │      │     │  └─ keyword-only, has a default
      │  │      │     └─ keyword-only, REQUIRED (it is after *args)
      │  │      └─ collect leftover POSITIONAL args into a tuple
      │  └─ positional-or-keyword, default 2
      └─ positional-or-keyword, required
```

Read that top to bottom until it's boring. Then the two "marker" forms:

### The bare `*` — a separator, not a wildcard

```python
def make(name, *, debug=False): ...
```

It takes no value and has no name. It means: **everything after me is keyword-only.**

```python
make("app", debug=True)   # ✅
make("app", True)         # ❌ TypeError: make() takes 1 positional argument but 2 were given
```

That error message is worth decoding, because it confused you in the diagnostic. Python says
"takes 1 positional argument" — from its point of view `debug` is *not a positional parameter
at all*, so there is exactly one slot (`name`) and you supplied two values. It isn't
complaining about the type `True`; it never got far enough to look at the value.

Why would anyone want this? Because `make("app", True)` is unreadable at the call site — true
*what*? Forcing `debug=True` makes the call self-documenting. FastAPI does this aggressively,
which is why you'll write `response_model=...` and `status_code=...` rather than bare values.

### The `/` — positional-only

```python
def clamp(value, /, low=0):  ...
```

The mirror image: **everything before me is positional-only.** Rarer, mostly in stdlib and C
code, but you'll see it in signatures. `clamp(value=5)` fails because `value` has no name from
the caller's side.

### Canonical full order

```python
def f(pos_only, /, standard, *args, kw_only, **kwargs): ...
```

You'll never write all five. You need to *read* all five.

## The mirror trick — `*` and `**` at the call site

Same two symbols, opposite direction. This is the piece that makes it click:

| Where | `*` does | `**` does |
|---|---|---|
| in a **def** | **collects** loose positionals → tuple | **collects** loose keywords → dict |
| in a **call** | **spreads** an iterable → positionals | **spreads** a dict → keywords |

```python
args = (1, 2)
kwargs = {"debug": True}
f(*args, **kwargs)      # identical to f(1, 2, debug=True)
```

If you know JS: `f(...args)` is `f(*args)`. There's no JS equivalent of `**` because JS has no
keyword arguments — that's why this half feels alien.

And now the pattern you'll meet constantly, the **pass-through**:

```python
def wrapper(*args, **kwargs):
    return fn(*args, **kwargs)     # collect anything, forward it unchanged
```

Collecting on the left, spreading on the right. That's how a decorator wraps a function whose
signature it doesn't know — including the one you'll write in task 7 of `exercises_01.py`.

## Reading the errors

These are the six you'll actually hit. Real output, generated from a live interpreter:

| Call | Error |
|---|---|
| `a(1)` on `def a(x, y)` | `missing 1 required positional argument: 'y'` |
| `a(1,2,3)` on `def a(x, y)` | `takes 2 positional arguments but 3 were given` |
| `b("app", True)` on `def b(x, *, debug=False)` | `takes 1 positional argument but 2 were given` |
| `c(x=1, y=2)` on `def c(x, /, y)` | `got some positional-only arguments passed as keyword arguments: 'x'` |
| `d(1, nope=2)` on `def d(x)` | `got an unexpected keyword argument 'nope'` |
| `d(1, x=2)` on `def d(x)` | `got multiple values for argument 'x'` |

The last one is subtle: `1` filled `x` positionally, then `x=2` tried to fill it again.

## Where this lands in FastAPI

```python
@app.get("/items", response_model=ItemOut, status_code=201)
```

`path` is positional; everything else is keyword-only by design. When you later write

```python
def read_item(item_id: int, q: str | None = None): ...
```

FastAPI **inspects that signature** — using `inspect.signature`, the same tool you'll use in
the exercises — to decide that `item_id` comes from the URL path and `q` from the query string.
Your signature *is* the API contract. That's the whole trick, and it's why this lesson comes
before everything else.

## Your task

```bash
uv run python lessons/00_python_fundamentals/exercises_00_1.py
```

Ten tasks, self-checking, stops at the first failure. Task 9 (pass-through decorator) and
task 10 (`inspect.signature`) are the ones that matter most — 9 is the pattern you'll write
by hand many times, and 10 is literally how FastAPI reads your code.

## Docs

- Tutorial: more on defining functions — <https://docs.python.org/3/tutorial/controlflow.html#more-on-defining-functions>
- Reference: function definitions — <https://docs.python.org/3/reference/compound_stmts.html#function-definitions>
- PEP 3102, keyword-only args (the *why*, short) — <https://peps.python.org/pep-3102/>
- PEP 570, positional-only args — <https://peps.python.org/pep-0570/>
- `inspect.signature` — <https://docs.python.org/3/library/inspect.html#inspect.signature>
