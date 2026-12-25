# Lesson 01 — Hello FastAPI

**Goal:** a running web server with one route, and an understanding of every piece involved.

---

## Concept 1 — `uv`, and why a virtualenv at all

Python installs packages into a *single shared location* per interpreter. Two projects needing
different versions of the same library will fight. A **virtualenv** is just a directory holding
its own `python` and its own `site-packages`, so each project is isolated.

Historically you did this by hand: `python -m venv .venv`, `source .venv/bin/activate`,
`pip install ...`, `pip freeze > requirements.txt`. That works, but `pip freeze` records what
*happened to be installed*, not what you actually asked for, and it doesn't lock transitive
versions reproducibly.

**`uv`** replaces that whole stack. It resolves dependencies, writes a real lockfile
(`uv.lock`), manages the `.venv` for you, and can even download the Python interpreter itself.
It's also ~10–100x faster, which matters when a LangChain install pulls 60 packages.

Two commands you'll use constantly:
- `uv add <pkg>` — add a dependency, update `pyproject.toml` + `uv.lock`, install it
- `uv run <cmd>` — run a command inside the project venv (no `activate` needed, ever)

> We pin Python **3.13**, not the 3.14 on your system. Brand-new CPython releases lag on
> prebuilt wheels for the ML/data stack, and you'd spend the first evening debugging C compiler
> errors instead of learning.

## Concept 2 — ASGI, uvicorn, and why FastAPI is async

A Python web framework doesn't talk to the network itself. It implements a *calling convention*
so any compliant server can drive it.

- **WSGI** (2003) — the old convention. One request = one blocking function call. Concurrency
  comes from threads/processes. Flask and Django were built on it.
- **ASGI** — the async successor. The app is an `async` callable, so one process can hold
  thousands of connections that are mostly *waiting* (on a database, on an HTTP call, on an LLM).

That last point is the whole reason this stack fits our project. An LLM call takes 2–10 seconds
and your CPU does nothing during it. With ASGI, one worker serves hundreds of those concurrently.

So the layering is:

```
HTTP request → uvicorn (ASGI server) → FastAPI (ASGI app) → your route function
```

`uvicorn` is the server. `FastAPI` is the app. They're separate packages on purpose.

## Concept 3 — the route decorator

```python
@app.get("/health")
def health():
    return {"status": "ok"}
```

`@app.get("/health")` is a **decorator** — it takes the function below it and registers it in
FastAPI's routing table under `GET /health`. It doesn't wrap or change the function; you could
still call `health()` yourself.

The returned `dict` is not the response. FastAPI serializes it to JSON, sets
`content-type: application/json`, and wraps it in a `200 OK`. You'll learn to control all of
that later.

---

## Your task

Run these yourself, one at a time, and read each output:

```bash
uv init --python 3.13 --no-workspace
uv add "fastapi[standard]"
```

Then create `app/__init__.py` (empty — it marks `app/` as a *package*) and write
`app/main.py` containing:

- an import of `FastAPI`
- an app instance named `app`
- a `GET /health` route returning `{"status": "ok"}`

Then run it:

```bash
uv run fastapi dev app/main.py
```

## Checkpoint

- [ ] `curl localhost:8000/health` returns `{"status":"ok"}`
- [ ] <http://localhost:8000/docs> shows an interactive API page you never wrote
- [ ] <http://localhost:8000/openapi.json> shows a machine-readable schema

The last two are free — FastAPI generates them from your type hints. That's its central trick,
and it's why type hints stop being optional in this codebase.

## Now break it on purpose

Do each, read the *exact* error, then undo it:

1. Rename `app = FastAPI()` to `application = FastAPI()` and restart. What does the error say,
   and how does `fastapi dev` know to look for `app`?
2. Return `{"status": {"ok"}}` (a `set`, not a `dict`). Where does it fail — at import, or only
   when you hit the route? Why?
3. Add a second route also at `/health`. Does it error, or does one silently win?

## Docs

- FastAPI first steps — <https://fastapi.tiangolo.com/tutorial/first-steps/>
- uv project basics — <https://docs.astral.sh/uv/guides/projects/>
- ASGI spec (skim the intro only) — <https://asgi.readthedocs.io/en/latest/introduction.html>
