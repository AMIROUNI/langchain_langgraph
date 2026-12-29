
from langchain.agents import create_agent
from langchain.agents.middleware import ToolErrorMiddleware, ToolCallRequest
from langchain.tools import tool
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if api_key is None:
    raise ValueError("The API key is missing from the .env file")

# Handle tool errors
def on_error(exc: Exception, request: ToolCallRequest) -> str | None:
    if isinstance(exc, ValueError):
        return (
            f"Tool {request.tool_call['name']} "
            f"failed with {type(exc).__name__}."
        )

    # Propagate other errors
    return None


# Define the tool
@tool
def get_weather(country: str) -> str:
    """Get the weather information for a country."""

    if country.lower() not in ["tunisia", "france"]:
        raise ValueError("Unsupported country")

    return f"The weather in {country} is sunny."


# Initialize the model
model = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.2
)


@tool
def search_tool(query:str)->dict[str,str]:
    """This  toll to make the agent serach for the user in database and get the user by the name"""
    users=[{"name":"amir","mail":"amir@yahoo.com"},
    {"name":"samir","mail":"samir@yahoo.com"}]
    for user in users:
        if user["name"].lower()==query.strip():
            return user
    return {"error":f"404 the user with name {query} not found in the database"}



    


from langchain.agents import create_agent
from langchain.agents.middleware import ModelRetryMiddleware

agent = create_agent(
    model="gpt-6.1-sol",
    tools=[search_tool],
    middleware=[
        ModelRetryMiddleware(
            max_retries=3,
            backoff_factor=2.0,
            initial_delay=1.0,
        ),
    ],
)

# Run the agent
result = agent.invoke({
    "messages": [
        {"role": "user", "content": "Give me the weather in italy."}
    ]
})

print(result["messages"][-1].content)

