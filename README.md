# langchain_langgraph

A collection of small learning examples for building LLM agents with **LangChain** and **LangGraph**, using **Groq** models (`openai/gpt-oss-20b`) through `langchain-groq`.

## Requirements

- Python 3.13+
- [uv](https://docs.astral.sh/uv/)
- A `GROQ_API_KEY` set in a `.env` file at the repository root:

```env
GROQ_API_KEY=your_key_here
```

## Setup & run

```bash
uv sync
uv run python src/langgraphe/simple_grahpe.py
```

## Project layout

| Folder | What it shows |
| --- | --- |
| `src/langgraphe/` | LangGraph basics: state graphs, nodes, conditional edges, loops and a ReAct tool-calling agent. |
| `src/middleware_lesson/` | LangChain agent middleware: model/tool retries, error handling, refusal handling and summarization. |
| `src/streaming_agent/` | Creating a tool-using agent and streaming its messages token by token. |
| `src/python_example/` | Scratch file / placeholder example. |

Each folder has its own `README.md` with more details about the individual files.
