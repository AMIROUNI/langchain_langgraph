# Streaming agent

A minimal tool-using agent built with `create_agent` and `ChatGroq`, demonstrating how to stream the agent's output.

## Files

- **`__init__.py`** – Package entry point with a placeholder `main()` function (default from `uv init`).
- **`streaming/main.py`** – Defines a `get_weather` tool, creates an agent with it, and calls `agent.stream(..., stream_mode="messages", version="v2")`. Each chunk is unpacked into the message token and metadata, and the token's content blocks plus the graph node name are printed as they arrive.

## Run

```bash
uv run python src/streaming_agent/streaming/main.py
```

Requires `GROQ_API_KEY` in `.env`.
