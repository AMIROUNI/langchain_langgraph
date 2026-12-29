# Middleware lessons

Examples of `create_agent` from LangChain with middleware. Middleware wraps the model and tool calls, letting you add retries, error handling, refusal handling and context summarization. Middleware runs in order: the first one in the list is the outermost layer.

## Files

- **`example_of_model_retry_middleware.py`** – `ModelRetryMiddleware` wraps a fake failing model call (`fake_failure`, which raises `ConnectionError` twice) and retries until it succeeds.
- **`example_of_model_refusal_error.py`** – `ModelRefusalMiddleware` combined with a custom `@wrap_model_call` that returns a fake refusal for prompts containing "password". Refusals raise `ModelRefusalError`.
- **`example_of_tool_error_middleware.py`** – `ToolErrorMiddleware` with a custom `on_error` handler that converts tool exceptions (e.g. `ValueError` for unsupported countries) into a friendly message for the model instead of crashing.
- **`example_of_tool_retry_middleware.py`** – `ToolRetryMiddleware` retries failing tools (`ConnectionError`), then `ToolErrorMiddleware` handles the final failure. Shows one tool that recovers on the third attempt and one that always fails.
- **`example_of_summarization_middleware.py`** – `SummarizationMiddleware` automatically summarizes the conversation when it reaches 6 messages, keeping the last 2 unchanged. Runs as an interactive chat loop.

Run any file with:

```bash
uv run python src/middleware_lesson/<file>.py
```

All examples call `ChatGroq` and need `GROQ_API_KEY` in `.env`.
