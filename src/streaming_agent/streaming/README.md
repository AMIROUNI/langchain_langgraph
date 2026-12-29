# Streaming example

`main.py` creates a LangChain agent with a `ChatGroq` model and a dummy `get_weather` tool, then streams the response to the question "What is the weather is SF?" using `stream_mode="messages"`. It prints each streamed token's content blocks and the name of the graph node that produced it.

```bash
uv run python src/streaming_agent/streaming/main.py
```

Requires `GROQ_API_KEY` in `.env`.
