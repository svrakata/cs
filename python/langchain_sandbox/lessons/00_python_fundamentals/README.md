# Lesson 00 — Python fundamentals (the ones this stack actually uses)

This lesson exists because Lesson 01 moved too fast on syntax. We back up.

**Scope discipline:** we are *not* learning all of Python. We learn the syntax that
appears in FastAPI and LangChain code, in the order the later lessons need it.
Anything else can wait until it shows up in real code.

## The map

| # | Topic | Why it's here |
|---|---|---|
| 1 | modules, packages, `__init__.py`, imports | `app.main:app`, every file you'll write |
| 2 | functions: defaults, `*args`, `**kwargs`, keyword-only | FastAPI's whole API surface |
| 3 | type hints | the mechanism FastAPI is built on |
| 4 | comprehensions & unpacking | dense, everywhere |
| 5 | decorators — what `@` actually does | `@app.get("/health")` |
| 6 | classes & dunder methods | every Pydantic model |
| 7 | iterables, generators, `yield` | streaming LLM tokens |
| 8 | context managers (`with`) | app lifespan, files, DB sessions |
| 9 | `async` / `await` | every LLM call |

## Step 1 — the diagnostic (do this first)

`diagnostic.py` is 12 short snippets. **Write your prediction in each `# PREDICT:`
comment before running it.** Then run:

```bash
uv run python lessons/00_python_fundamentals/diagnostic.py
```

Guessing is fine. "No idea" is a useful answer. The point is not to score well — it's
to find out which of the 9 topics above we can skip and which we drill. Self-report
doesn't work for this, because the syntax you don't *notice* is confusing is the kind
that produces bugs you can't explain later.

Report back which ones surprised you.

## Step 2 — exercise set 01

`exercises_01.py` — eight tasks covering the syntax that appeared in Lesson 01.
Each has a `raise NotImplementedError` to replace, and asserts that check it.

```bash
uv run python lessons/00_python_fundamentals/exercises_01.py
```

It stops at the first failure. Fix, re-run, repeat until `ALL PASSED`.

Rules:
- **Read every traceback fully.** Learning to read Python tracebacks is half of what
  this set teaches. The last line tells you *what*; the lines above tell you *where*.
- Don't look up solutions. Do ping me if you're stuck more than ~10 minutes on one
  task — past that you're not learning, just grinding.
- Task 7 (write a decorator) is the hard one. It's also the one that makes
  `@app.get("/health")` stop looking like magic. Expect to fight it.

## Reference

- Python tutorial, functions — <https://docs.python.org/3/tutorial/controlflow.html#defining-functions>
- Comprehensions — <https://docs.python.org/3/tutorial/datastructures.html#list-comprehensions>
- Type hints (`typing`) — <https://docs.python.org/3/library/typing.html>
- Generators — <https://docs.python.org/3/tutorial/classes.html#generators>
- Real Python on decorators (the clearest walkthrough) — <https://realpython.com/primer-on-python-decorators/>
