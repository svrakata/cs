# Task shortcuts — the "npm scripts" of this project.
# Run with:  make dev  /  make health  /  make config
# NOTE: each recipe line below is indented with a TAB, not spaces (Make requires it).

.PHONY: dev health config

dev:
	uv run uvicorn app.main:app --reload

health:
	curl -s localhost:8000/health

config:
	curl -s localhost:8000/debug/config

chat:
	curl -s -X POST localhost:8000/chat -H 'content-type: application/json' -d '{"message":"hi"}'

chat_empty:
	curl -s -X POST localhost:8000/chat -H 'content-type: application/json' -d '{}'

chat_empty_message:
	curl -s -X POST localhost:8000/chat -H 'content-type: application/json' -d '{"message":""}'

chat_stream:
	curl -s -X POST localhost:8000/chat/stream -H 'content-type: application/json' -d '{"message":"hi, tell me a short story"}'

chunking: curl -s localhost:8000/chunking
