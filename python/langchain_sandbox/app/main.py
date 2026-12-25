from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from app.config import settings
from app.schemas import ChatResponse, ChatRequest
from app.llm import chain

app = FastAPI()


@app.get("/health")
def health_route():
    return {"status": "ok"}


@app.get("/debug/config")
def debug_config():
    return {"model": settings.model}


@app.post("/chat")
async def chat(req: ChatRequest) -> ChatResponse:
    result = await chain.ainvoke({"message": req.message})
    return {"reply": result, "model": settings.model}


@app.post("/chat/stream")
async def chat_stream(req: ChatRequest):
    async def token_gen():
        async for token in chain.astream({"message": req.message}):
            yield token

    return StreamingResponse(token_gen(), media_type="text/event-stream")
