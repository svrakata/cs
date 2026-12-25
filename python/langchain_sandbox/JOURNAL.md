# Journal

Where we are, and what to circle back on. Newest entry at the bottom.

## Format
- **Lesson** — what we covered
- **Landed** — what code exists now
- **Shaky** — things to revisit
- **Next** — the immediate next step

---

## 2026-07-21 — Lesson 01: Hello FastAPI
- **Lesson:** started, then paused
- **Landed:** repo scaffolding, `.gitignore`, lesson trail, ASGI/event-loop deep dive
  + three runnable demos in `lessons/01_hello_fastapi/scratch/`
- **Shaky:** Python *syntax* is the bottleneck, not the concepts. The dict comprehension
  in `raw_asgi.py` was too dense for lesson 1 — my mistake, went too fast.
- **Next:** paused in favour of Lesson 00

## 2026-07-21 — Lesson 00: Python fundamentals (inserted before 01)
- **Lesson:** in progress
- **Landed:** `diagnostic.py` (12 predict-the-output snippets), `exercises_01.py`
  (8 self-checking tasks). Both verified working against a reference solution.
- **Diagnostic result (3 right, 1 partial, 8 wrong):**
  - Solid: decorator intuition (q06 — grasped that `fn` *is* the decorated function),
    star unpacking (q01), "hints aren't enforced at runtime" (q12).
  - **Gap 1 — function signatures (q04, q05).** Believed bare `*` was a "wildcard";
    it's a positional/keyword separator. Unclear on the args/kwargs three-bucket split.
  - **Gap 2 — object identity & mutability (q08, q09).** Alias vs copy; mutable default
    args evaluated once at `def` time (JS evaluates per call — key contrast).
  - **Gap 3 — generator laziness (q07).** Thought the body runs up to the first `yield`
    on call. It doesn't run at all until consumed. Blocks streaming later.
  - **Gap 4 — small facts (q02, q03, q10, q11).** `!r` is repr not reverse; dict comp
    yields values too (wrote set syntax); `[]`/`{}` falsy in Python but truthy in JS;
    the comma makes the tuple, not the parens.
  - Terminology correction given: Python is strongly + dynamically typed, not weakly typed.
- **Next:** Lesson 00 split into four sub-lessons in priority order —
  00.1 signatures, 00.2 identity/mutability, 00.3 laziness/generators, 00.4 small facts.
  Then `exercises_01.py` to `ALL PASSED`, then resume Lesson 01.

## 2026-07-21 — Lesson 00.1: Function signatures
- **Lesson:** written, awaiting the user's run
- **Landed:** `00_1_signatures.md` + `exercises_00_1.py` (10 tasks; task 1 is a free
  warm-up). Both verified: reference solution passes 10/10, stub fails at task 2.
  Error-message table in the doc was generated from a live interpreter, not recalled.
- **Key framing used:** a call site has two channels (position, name); every signature
  symbol just routes between them. `*` and `**` *collect* in a `def` and *spread* in a
  call — same symbols, opposite direction. Pass-through = collect left, spread right.
- **Shaky:** —
- **Next:** user works `exercises_00_1.py` to ALL PASSED. Watch tasks 9 (pass-through
  decorator) and 10 (`inspect.signature`) — those two carry the FastAPI payoff.
  Then 00.2 identity & mutability.

## 2026-07-21 — Lesson 00.2: Unpacking & comprehensions
- **Reordering:** user said unpacking and one-liners are "really unknown and anticlimactic"
  and asked to drill them hard, so these became 00.2. Identity/mutability slides to 00.3.
- **Landed:** `00_2_unpacking_and_comprehensions.md` + `exercises_00_2a_unpacking.py`
  (14 tasks, indexing banned) + `exercises_00_2b_comprehensions.py` (16 tasks, comprehension
  required). All verified: both reference solutions pass, both stubs fail at task 1.
- **Key framing used:** unpacking = "pattern on the left, any iterable on the right", and it
  is ONE mechanism reused in for-loops, returns, call sites, and literals. Comprehension =
  "a for loop that builds a collection, output expression moved to the front" — always
  desugar to the loop when confused. Explicit drill on the two `if` positions
  (trailing = filter, leading + else = transform).
- **Shaky:** —
- **Next:** user works 2a then 2b. Watch 2a task 14 and 2b tasks 5, 11, 16.
  Then 00.3 identity & mutability. Lesson 01 still parked.

## 2026-07-21 — MODE CHANGE: build-first
- User: *"i need a real project to code on to mess it up and to fix it... learning this way is
  too slow -> i will ask on the way."* Drills are paused, possibly for good.
- **New shape:** `BUILD.md` holds staged specs + acceptance criteria + a deliberate break-it
  list. User writes `app/`; I review and answer questions as they arrive. Teach from their real
  tracebacks, not from assigned exercises.
- **Carry-over gaps to watch for in their real code:** missing `return`, `join`/`sorted`,
  `/` vs `*` in signatures, comprehensions. Correct these in context when they show up.
- **Repo state at switch:** not initialized — no `pyproject.toml`, no venv, `app/` empty.
  `lessons/00_python_fundamentals/exercises_00_1.py` left at tasks 5–10 unfixed.
- **Stack decided:** FastAPI + `langchain` + `langchain-anthropic`, `claude-opus-4-8`,
  key via `.env` + `pydantic-settings`.
- **Next:** user runs Stage 0 (`uv init`, `uv add`) then Stages 1–5 in `BUILD.md`.

## 2026-07-23 — Build progress: Stages 0–3 done
- **Stage 0:** `uv init --python 3.13 --no-workspace`, deps added. Hit a real bug —
  `fastapi[standart]` typo (unknown extra silently ignored → no uvicorn/cli). Fixed to
  `standard`. Good lesson landed: package-name typos error, extra-name typos are silent.
- **Stage 1:** `app/main.py` `GET /health`. Did all three break-it exercises (missing `app`
  attr = load-time error; set→list coercion via jsonable_encoder at request time; dup route
  top-wins silently).
- **Import style decided:** package style — `app/__init__.py` (empty), imports are
  `from app.config import settings`, launch with `uv run uvicorn app.main:app --reload`
  (not `fastapi dev`, to avoid the flat `main:app` double-import footgun).
- **Stage 2:** `app/config.py` — `Settings(BaseSettings)`, fields `model` (default
  `claude-opus-4-8`) + `anthropic_api_key` (required), `env_file=".env"`, `extra="ignore"`.
  `/debug/config` returns model only; verified key does NOT leak.
- **Stage 3:** `app/schemas.py` — `ChatRequest(message: str = Field(min_length=1))`,
  `ChatResponse(reply, model)`. Stub `POST /chat` echoes. All 422 cases verified via
  TestClient (missing vs string_too_short). Taught the 422 `detail`/`loc` anatomy.
- **Tooling:** `Makefile` added as npm-scripts equivalent (`make dev/health/config/chat/...`).
  User asked about Make internals — mid-explanation when interrupted; may revisit.
- **Next:** Stage 4 — `app/llm.py` (build `ChatAnthropic` once at import) + wire real
  `POST /chat` via `await model.ainvoke(...)`, reply is `.content`. Watch: async def + sync
  invoke is break-it #1. First real API call / token spend here.

## 2026-07-26 — Stages 4–5 done: working streaming chat API
- **Stage 4:** `app/llm.py` builds `ChatAnthropic(model=settings.model, api_key=...)` once at
  import. `POST /chat` is `async def` + `await model.ainvoke(req.message)`, reply `.content`.
  - **Hit break-it #1 live** (probably by accident): wrote `async def` + sync `model.invoke()`.
    It "responded" fine on one request → led to a full event-loop deep-dive. Also caught a
    second bug: hardcoded `"hello"` instead of `req.message` (endpoint ignored its input).
    Both fixed.
- **Event loop taught thoroughly** (langchain-anthropic 1.5.0): sync vs async, the loop as a
  single cooperative worker, `await` = the only yield point, `ainvoke`/`await` pairing, why
  `await model.invoke(...)` both blocks AND raises TypeError, async≠parallel (GIL, I/O-bound).
  Grounded in their own `coroutines.py` output. This clicked.
- **Stage 5:** `POST /chat/stream` — inner async generator `async for token in
  model.astream(req.message): yield token.content`, wrapped in `StreamingResponse`
  (media_type text/event-stream). Verified trickling with `curl -N`. Generators (00.q07) +
  async finally fused into an async generator.
- **Milestone:** full streaming LLM chat API running. Stack: FastAPI + pydantic-settings +
  Pydantic schemas + langchain-anthropic, config via `.env`, `Makefile` task shortcuts.
- **Loose ends (not blocking):** BUILD.md "break it on purpose" list (6 items) mostly not done;
  Makefile-internals explanation was interrupted; SSE `data:` framing deferred (raw tokens for now).
- **Next:** Stage 6 — prompt templates + chains (the `|` pipe). Core LangChain composition and
  the prerequisite mental model for RAG. Then the document Q&A / RAG arc.

## 2026-07-28 — Stage 6 done: prompt template + chain + parser
- `app/llm.py`: `prompt = ChatPromptTemplate.from_messages([("system",...),("human","{message}")])`,
  `chain = prompt | model | StrOutputParser()`. Both routes pass dict `{"message": req.message}`
  and yield/return the plain string.
- **Concepts taught:** the `|` pipe (output of each stage → input of next); `{message}` is a
  deferred template placeholder (parse at import, substitute at invoke) — NOT an f-string;
  the `(role, content)` tuples are message-role shorthand (system/human/ai) and one LIST arg,
  not two params; single-var templates accept a bare string but a dict is the robust habit
  (breaks with 2+ vars — showed the TypeError).
- **Real bug that motivated the parser:** `/chat/stream` crashed with
  `'list' object has no attribute 'encode'` — LangChain `.content` is polymorphic (str OR a
  list of content blocks); Anthropic streaming emits the list form. `StrOutputParser()` (or
  `.text`) normalizes it. This is the textbook reason parsers exist.
- **User's architectural question (answered conceptually):** understood our stack is stateless
  inference; asked about conversation storage + agent loop w/ max turns. Mapped the 3 layers
  (stateless call → +memory → +tools/loop). LangGraph (1.2.9, installed) is the foundation:
  checkpointer = memory keyed by thread_id; recursion_limit = max turns; `create_agent`
  (langchain.agents, available) = prebuilt tool-calling loop.
- **Next fork:** RAG (document Q&A — the project's north star; retriever|prompt|model chain) vs
  memory (thread_id, remembers across turns). Leaning RAG. KEY DECISION for RAG: embeddings —
  Anthropic has NO embeddings API, so use a LOCAL model (sentence-transformers via
  langchain-huggingface, no extra key) rather than OpenAI. Vector store: start with
  InMemoryVectorStore.

## 2026-07-30 — Stage 7a + 7b done: chunk + embed + retrieve
- **7a** (`app/rag.py`): `load_chunks()` reads `data/handbook.md` with a `with` block,
  `RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)` → 6 section-aligned
  chunks. Taught: context managers (`with`, minimal scope, auto-close), `if __name__ ==
  "__main__"` guard vs function (function = reusable+lazy, guard = script entry point),
  EAFP vs LBYL error handling (let FileNotFoundError propagate, handle at the boundary),
  the recursive splitter separator ladder + `from_language` presets.
- **7b — I WROTE THIS ONE (user asked: "implement it, i want to see it").** Departed from
  the type-it-yourself norm for this wiring-heavy stage; told user I'm handing the keyboard
  back for 7c. `HuggingFaceEmbeddings("sentence-transformers/all-MiniLM-L6-v2")` (local,
  ~90MB, CPU, no key), `InMemoryVectorStore.from_documents(chunks, embeddings)`,
  `similarity_search`. Added deps `langchain-huggingface` + `sentence-transformers` (pulled
  torch/CUDA — hefty).
- **Payoff demonstrated:** query "vacation days" retrieved the "annual leave / 26 days" chunk
  though "vacation" appears nowhere in the doc — semantic match, not keyword. This landed.
- **Concepts:** index-time (embed chunks, store) vs query-time (embed question, search);
  same embedder both phases; embeddings run local + free, only generation costs tokens.
- **Next: 7c — USER TYPES.** retriever = `store.as_retriever()`; RAG prompt with `{context}`
  + question; chain retrieve→format context→`prompt|model|parser`; new `POST /ask`. Test:
  "vacation days"→26 (grounded), out-of-doc question→declines. Also: add missing-file
  handling at the route boundary; consider moving doc path into settings.

## 2026-08-02 — Side quest done: Library (OOP fundamentals)
- `lessons/side_quests/library.py` — ALL PASSED (verified). Book/Member/Library entities +
  borrow/return/availability logic. Requested by user for syntax practice; ran alongside RAG.
- **Concepts covered (first formal OOP):** `class`, `__init__`/`self`, methods, `__repr__`
  and `__eq__` dunders (default identity-eq + ugly repr vs custom value-eq + readable);
  `@property` (state-vs-action: `is_available` reads like state → property candidate; also
  explained why they hit the "forgot `()`" bug — a method ref is truthy, must call it);
  `@dataclass` stretch (`field(init=False)` + `__post_init__` for the derived
  `available_copies`; auto __init__/__repr__/__eq__); lambda + filter/map vs comprehensions
  (comprehension preferred, lambda's real niche is `key=` in sorted/max/min); dict `[key]`
  raises KeyError vs `.get()`→None (JS returns undefined — key contrast); generator
  expression (the paren-flavor comprehension, parens absorbed by `sorted(...)`).
- **User is enjoying + engaging deeply** — lots of sharp "why" questions, seeing through
  abstractions (e.g. "Document is just a data shape, store it in ES/Redis how you want" —
  correct). Also had a good "does Python enforce bad practices?" discussion → permissive
  language + strict tooling (ruff/pyright) is the answer.
- **Deferred TODO:** add a linter+type-checker stage (ruff + pyright, wire into Makefile) —
  discussed, agreed to do it AFTER 7c.

## RESUME POINT (context cleared here)
- **Build state:** Stages 0–6 done; RAG 7a (chunk) + 7b (embed/store) done. Streaming chat API
  + local HF embeddings + InMemoryVectorStore all working.
- **DO NEXT: Stage 7c** (user types) — the `/ask` RAG route. Spec in BUILD.md + the "Next: 7c"
  bullet above. This is the RAG payoff (grounded answers + honest declines).
- **After 7c:** ruff+pyright tooling stage; then memory (thread_id) or upload endpoint/PDF.
- **Teaching mode:** build-first, USER TYPES `app/` code (I explain + review). Exception was
  7b which the user explicitly asked me to write. Back to user-types for 7c.
