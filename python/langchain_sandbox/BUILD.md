# BUILD — the actual project

Document Q&A API. Ships in stages; every stage runs. You write `app/`, I review and answer.

Model: `claude-opus-4-8`. Swap to `claude-haiku-4-5` if you want it cheaper — same code.

---

## Stage 0 — bootstrap

```bash
uv init --python 3.13 --no-workspace
uv add "fastapi[standard]" langchain langchain-anthropic pydantic-settings
```

Put your key in `.env` at the repo root (already gitignored):

```
ANTHROPIC_API_KEY=sk-ant-...
```

## Stage 1 — `app/main.py`

- `app = FastAPI()`
- `GET /health` → `{"status": "ok"}`

**Done when:** `uv run fastapi dev app/main.py` serves it and `/docs` renders.

## Stage 2 — `app/config.py`

Settings via `pydantic_settings.BaseSettings` — reads `.env`, exposes `anthropic_api_key`
and `model` (default `claude-opus-4-8`). One module-level `settings = Settings()`.

**Done when:** a `GET /debug/config` route returns the model name but **never** the key.

## Stage 3 — `app/schemas.py`

```
ChatRequest:  message: str        (min_length 1)
ChatResponse: reply: str, model: str
```

**Done when:** `POST /chat` with `{}` returns **422** and the error body names the missing field.

## Stage 4 — `app/llm.py` + `POST /chat`

- `ChatAnthropic(model=..., api_key=...)` built once at import, not per request
- route takes `ChatRequest`, returns `ChatResponse`
- LangChain call: `await model.ainvoke(request.message)` → the reply text is `.content`

**Done when:** `curl -X POST localhost:8000/chat -H 'content-type: application/json' -d '{"message":"say hi in 3 words"}'`
returns real model output.

## Stage 5 — streaming `POST /chat/stream`

- `async for chunk in model.astream(...)` → yield `chunk.content`
- wrap in `fastapi.responses.StreamingResponse`, `media_type="text/event-stream"`

**Done when:** `curl -N` shows tokens arriving progressively, not all at once.

---

## Then break it — on purpose, one at a time

1. Make the `/chat` route `async def` but call the **sync** `model.invoke()`. Fire 3 concurrent
   curls. Time them. (This is `blocking_demo.py` for real.)
2. Delete `ANTHROPIC_API_KEY` from `.env`. What raises, and *when* — import or request?
3. Return a bare `dict` from `/chat` instead of `ChatResponse`. Does FastAPI complain? Does `/docs` change?
4. Add `response_model=ChatResponse` and return an extra key. What happens to the extra key?
5. Send `{"message": ""}`. Then remove `min_length` and send it again — where does it fail now?
6. Set `model="claude-nope-9"`. Read the full traceback — how many layers deep is the real error?

---

## Stage 6 — prompt templates + chains (the `|`)

Right now `/chat` sends the raw user string to the model — no system prompt, no structure.
This stage introduces LangChain's core abstraction: composing Runnables with `|`.

- a `ChatPromptTemplate` with a **system** message (give the assistant a job/persona) plus a
  `{message}` placeholder for the user's text
- build a chain: `chain = prompt | model` (later `prompt | model | StrOutputParser()`)
- rewire `/chat` and `/chat/stream` to drive the **chain** instead of the bare model:
  `await chain.ainvoke({"message": req.message})` / `chain.astream({"message": ...})`

**Done when:** the assistant visibly obeys the system prompt (e.g. system = "answer in exactly
one sentence" → replies are one sentence), and both routes run through the chain.

**Why it matters:** RAG, memory, and agents are all just bigger chains. `retriever | prompt |
model` is the RAG shape — this stage is the mental model for everything after it.

## Stage 7 — RAG (document Q&A)

Doc under `data/`. Local embeddings (`sentence-transformers`, no key — Anthropic has none).
Vector store: `InMemoryVectorStore` to start. Built as a longer chain.

### 7a — load + chunk
- read the file (`with open(...)`), split with `RecursiveCharacterTextSplitter`
  (`chunk_size`, `chunk_overlap`) → `list[Document]`
- **Done when:** a script prints N chunks and you can see overlap between consecutive ones.

### 7b — embed + store
- `HuggingFaceEmbeddings` (local model, e.g. `BAAI/bge-small-en-v1.5`) — downloads once
- `InMemoryVectorStore.from_documents(chunks, embeddings)`
- **Done when:** a similarity search for a question returns the relevant chunk(s).

### 7c — retrieve + answer (the RAG chain)
- retriever = `store.as_retriever()`; prompt gains a `{context}` slot
- chain: retrieve chunks → format into `{context}` → `prompt | model | parser`
- new route `POST /ask`
- **Done when:** `/ask "how many vacation days?"` answers **26** (grounded), and a question the
  doc can't answer is declined rather than hallucinated.

## Later stages (not yet)

real upload endpoint (UploadFile) → PDF parsing → chat history → tools/agent → tests.
