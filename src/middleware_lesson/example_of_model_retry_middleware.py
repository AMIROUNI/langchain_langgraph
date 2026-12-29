from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.agents.middleware import ModelRetryMiddleware, wrap_model_call
from langchain.tools import tool
from langchain_groq import ChatGroq

load_dotenv()

attempts = 0


@wrap_model_call
def fake_failure(request, handler):
    global attempts
    attempts += 1
    print(f"model attempt {attempts}")
    if attempts <= 2:
        raise ConnectionError("Fake: model server is down")
    return handler(request)  # the real call to Groq


@tool
def search_tool(query: str) -> dict[str, str]:
    """Search a user by name and return their name and email."""
    users = {"amir": "amir@yahoo.com", "samir": "samir@yahoo.com"}
    name = query.strip().lower()
    if name in users:
        return {"name": name, "email": users[name]}
    return {"error": f"User '{query}' not found"}


agent = create_agent(
    model=ChatGroq(model="openai/gpt-oss-20b", temperature=0),
    tools=[search_tool],
    middleware=[
        ModelRetryMiddleware(  # outer: retries
            max_retries=3,
            retry_on=(ConnectionError,),
            initial_delay=1.0,
            backoff_factor=2.0,
            jitter=False,
            on_failure="continue",
        ),
        fake_failure,  # inner: fails
    ],
)

if __name__ == "__main__":
    result = agent.invoke(
        {"messages": [{"role": "user", "content": "Give me the email of samir"}]}
    )
    for msg in result["messages"]:
        msg.pretty_print()
    print("\nTotal model attempts:", attempts)