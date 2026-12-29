from typing import TypedDict, Annotated, Sequence

from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langchain.tools import tool
from langgraph.prebuilt import ToolNode, tools_condition

from langchain_core.messages import BaseMessage, HumanMessage
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os
load_dotenv()

api_key= os.getenv("GROQ_API_KEY")
if api_key == None :
    raise ValueError("your api key is messing  from .env ")


class AgentState(TypedDict):
    messages: Annotated[Sequence[BaseMessage], add_messages]
    

llm= ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0
)


@tool
def add(a:int,b:int):
    """this to make addintinoll operation "+" """
    return a+b 

llm_with_tool=llm.bind_tools([add])


def process(state: AgentState) -> AgentState:
    response = llm_with_tool.invoke(state["messages"])

    return {"messages": [response]}



graph = StateGraph(AgentState)

graph.add_node("bot", process)
graph.add_node("tools", ToolNode([add]))

graph.add_edge(START, "bot")

graph.add_conditional_edges("bot", tools_condition)

graph.add_edge("tools", "bot")
graph.add_edge("bot",END)

app = graph.compile()

result=app.invoke({"messages":[HumanMessage(content="so what is 5 +2093")]})

print(result["messages"][-1].content)

