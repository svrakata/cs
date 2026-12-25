"""A complete ASGI application. No framework. This is all FastAPI ultimately is.

Run:  uv run uvicorn raw_asgi:app --app-dir lessons/01_hello_fastapi/scratch
Then: curl -i localhost:8000/anything
"""


async def app(scope, receive, send):
    # `scope` describes the connection. Print it once and read it -- it is just a dict.
    print("SCOPE:", {k: scope[k] for k in ("type", "method", "path") if k in scope})

    if scope["type"] != "http":
        return

    # A response is not returned. It is *sent* as a sequence of events.
    await send(
        {
            "type": "http.response.start",
            "status": 200,
            "headers": [(b"content-type", b"text/plain")],
        }
    )

    # Because the body is a stream of events, you can send it in pieces.
    # This is exactly the mechanism we will use to stream LLM tokens later.
    for chunk in (b"hello ", b"from ", b"a raw ", b"ASGI app\n"):
        await send({"type": "http.response.body", "body": chunk, "more_body": True})

    # more_body=False (the default) closes the response.
    await send({"type": "http.response.body", "body": b""})
