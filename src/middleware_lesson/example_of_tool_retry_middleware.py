import os

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.agents.middleware import ToolErrorMiddleware, ToolRetryMiddleware
from langchain.messages import AIMessage, ToolMessage
from langchain.tools import tool
from langchain.tools.tool_node import ToolCallRequest
from langchain_groq import ChatGroq

load_dotenv()
if not os.getenv("GROQ_API_KEY"):
    raise ValueError("GROQ_API_KEY is missing from the .env file")

attempts = {"get_email": 0, "get_phone": 0}


@tool
def get_email(name: str) -> str:
    """Get the email of a user by name."""
    attempts["get_email"] += 1
    print(f"  get_email attempt {attempts['get_email']}")
    if attempts["get_email"] < 3:  # fails on attempts 1 and 2
        raise ConnectionError("Email server is down")
    return f"{name.lower()}@yahoo.com"


@tool
def get_phone(name: str) -> str:
    """Get the phone number of a user by name."""
    attempts["get_phone"] += 1
    print(f"  get_phone attempt {attempts['get_phone']}")
    raise ConnectionError("Phone server is down")  # always fails


def on_error(exc: Exception, request: ToolCallRequest) -> str:
    return f"{request.tool_call['name']} failed: {exc}. Do not call it again."


agent = create_agent(
    model=ChatGroq(model="openai/gpt-oss-20b", temperature=0),
    tools=[get_email, get_phone],
    middleware=[
        ToolErrorMiddleware(on_error),  # outer: handles the final failure
        ToolRetryMiddleware(           # inner: retries first
            max_retries=3,
            retry_on=(ConnectionError,),
            initial_delay=1.0,
            backoff_factor=2.0,
            jitter=False,
            on_failure="error",
        ),
    ],
)

if __name__ == "__main__":
    result = agent.invoke(
        {"messages": [{"role": "user", "content": "Give me the email and phone of amir"}]}
    )

    tool_calls = 0
    for i, msg in enumerate(result["messages"], 1):
        print(f"\n--- message {i}: {type(msg).__name__} ---")
        msg.pretty_print()
        if isinstance(msg, AIMessage):
            tool_calls += len(msg.tool_calls)
            print("tool_calls:", msg.tool_calls)
            print("tokens:", msg.usage_metadata)
        if isinstance(msg, ToolMessage):
            print("call id:", msg.tool_call_id, "| status:", msg.status)

    print("\nTool calls asked by the model:", tool_calls)
    print("Real function executions:", attempts)