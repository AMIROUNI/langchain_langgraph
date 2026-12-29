# LangGraph examples

Examples of building stateful graphs with `langgraph`. Each script defines a `StateGraph` with a `TypedDict` state, adds nodes (Python functions that read/update the state), connects them with edges, compiles the graph and invokes it.

## Files

- **`simple_grahpe.py`** – Minimal graph with one node. Takes a list of numbers and an operation (`+` or `*`), computes the sum or product and prints the result.
- **`multipul_node.py`** – Graph with several nodes and conditional routing. The `sayhello` node sets a greeting, then a router chooses `kber` or `khdame` based on the age.
- **`multi_condition.py`** – Two separate conditional routers in one graph: the first chooses addition/subtraction for `number1` & `number2`, the second for `number3` & `number4`.
- **`loop_condition.py`** – Loop example. The `plus` node increments a counter, and a conditional edge loops back to `plus` until the counter reaches 5, then goes to `END`.
- **`ReAct.py`** – ReAct-style agent with LangGraph: a model node (`process`) bound to an `add` tool, plus a prebuilt `ToolNode`. `tools_condition` routes between calling tools and ending the graph.
- **`bot.py`** – A chat loop using a compiled graph with a single `bot` node that calls `ChatGroq`. Keeps conversation history in a `messages` list. Type `exit` to quit.

Run any file with:

```bash
uv run python src/langgraphe/<file>.py
```

The Groq-based scripts (`ReAct.py`, `bot.py`) require `GROQ_API_KEY` in `.env`.
