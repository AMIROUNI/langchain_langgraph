
from langgraph.graph import StateGraph, START, END
from typing import TypedDict
from langchain_core.messages import HumanMessage, BaseMessage,SystemMessage
from dotenv import load_dotenv
from langchain_groq import ChatGroq
import os

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if api_key is None:
    raise ValueError("API key is missing from .env")

model = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0,
)


class AgentState(TypedDict):
    messages: list[BaseMessage]


def bot(state: AgentState) -> AgentState:

    response = model.invoke(state["messages"])

    print(f"\nAI: {response.content}")

    return {
        "messages": state["messages"] + [response]
    }


# Build graph
graph = StateGraph(AgentState)

graph.add_node("bot", bot)

graph.add_edge(START, "bot")
graph.add_edge("bot", END)

agent = graph.compile()

system_message=SystemMessage(content='your role  now as  a doctor so you should jsut  make  with a positive advice   dot   out of the context  jsut be a docter your name is docou  you should not make a repose for  any samthing else just a medicall repose   and be positve ')
# Chat loop
messages : list[BaseMessage] =[]#  empty list 
messages.append(system_message)

while True:

    user_prompt = input("\nUser: ")

    if user_prompt.lower() == "exit":
        print("Goodbye!")
        break

    messages.append(HumanMessage(content=user_prompt))  # message = [humanmessage(content="hello my name is amir")]   #  second prompt=> messages= [[humanmessage(content="hello my name is amir")] ,AIMessage(conteent="Hello Amir! 👋 How can I help you today?"],humanaMessage(content="what is my namee")

    result = agent.invoke({
        "messages": messages
    })      # result  ===> satate  agentstate  == >  result ={ messages: [[humanmessage(content="hello my name is amir")] ,AIMessage(conteent="Hello Amir! 👋 How can I help you today?"] }

    messages = result["messages"]  #messages= [[humanmessage(content="hello my name is amir")] ,AIMessage(conteent="Hello Amir! 👋 How can I help you today?"]
   # limit wndows ==> 