import os
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_groq import ChatGroq
from dotenv import load_dotenv     # uv add dotenv



load_dotenv()

api_key=os.getenv("GROQ_API_KEY")
if api_key==None :
    raise ValueError("your groq api key is missing from .env file")

@tool
def get_weather(city: str)-> str :
    """ Get weather for a given city .   """
    return f"It's always sunny in {city}!"

model=ChatGroq(
        model="openai/gpt-oss-20b",
        temperature=0.2,
        api_key=api_key)



agent =create_agent(
        model=model,
        tools=[get_weather])

for chunk in agent.stream(
        {"messages":[{"role":"user","content":"What is the weather is SF?"}]},
        stream_mode="messages",
        version="v2",):
    if chunk["type"] == "messages":
        token,metadata=chunk["data"]
        print(f"node: {metadata['langgraph_node']}")

        print(f"content : {token.content_blocks}")
        print("\n")
