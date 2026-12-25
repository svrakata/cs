"""FastAPI's most surprising behaviour: `async def` is the DANGEROUS one.

Needs fastapi installed (uv add "fastapi[standard]").

Run: uv run fastapi dev lessons/01_hello_fastapi/scratch/blocking_demo.py

Then fire two concurrent requests at each and compare wall-clock time:

    time (curl -s localhost:8000/sync  & curl -s localhost:8000/sync  & wait)
    time (curl -s localhost:8000/async & curl -s localhost:8000/async & wait)
"""

import time

from fastapi import FastAPI

app = FastAPI()


@app.get("/sync")
def blocking_sync():
    """A plain `def` route.

    FastAPI sees it is not a coroutine function and runs it in a THREAD POOL
    (starlette.concurrency.run_in_threadpool, backed by anyio -- 40 threads by
    default). The event loop stays free. Blocking here is safe.

    Two concurrent requests => ~3 seconds total.
    """
    time.sleep(3)
    return {"route": "sync"}


@app.get("/async")
async def blocking_async():
    """An `async def` route.

    FastAPI awaits this directly ON the event loop. time.sleep() does not yield,
    so the entire server -- every other connection -- is frozen for 3 seconds.

    Two concurrent requests => ~6 seconds total.
    """
    time.sleep(3)
    return {"route": "async"}


@app.get("/async-correct")
async def correct_async():
    """`async def` done right: every wait is awaited, so control returns to the loop.

    Two concurrent requests => ~3 seconds total, and unlike /sync it costs no thread.
    This is the shape every LLM call in this project will have.
    """
    import asyncio

    await asyncio.sleep(3)
    return {"route": "async-correct"}
