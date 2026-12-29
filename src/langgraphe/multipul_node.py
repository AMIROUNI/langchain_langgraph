from typing import Dict, TypedDict
from langgraph.graph import StateGraph ,START,END


class AgentState(TypedDict):
    age: int
    name: str 
    final: str
 
 
 
 
def hello(state:AgentState)->AgentState:
    """this to persent the user"""
    state['age']=state["age"]+1
    state['final']=f"hello my name is {state['name'] } and my age is {state['age']} "
    return state 
 
 
def kber(state:AgentState)->AgentState:
    """this to persent the user"""
    state['age']=state['age']+2
    state['final']=f"hello my name is {state['name'] } and my age is {state['age']} "
    return state

def khdame(state:AgentState)-> AgentState:
    """this to persent the user"""
    state['age']=state['age']+10
    state['final']=f"hello my name is {state['name'] } and my age is {state['age']} "
    return state

def decided(state: AgentState)-> str:
    if state['age'] > 23 :
       return   "khdame"
    return "kber"
  
graph=StateGraph(AgentState)
graph.add_node("sayhello",hello)
graph.add_node("kber",kber)
graph.add_node("khdame",khdame)
graph.add_node("router",lambda state: state)
                                                              #         -> kber
graph.add_edge(START,"sayhello")         # start -> sayhello -> router             -> end 
graph.add_edge("sayhello","router")                           #         -> khadem 

graph.add_conditional_edges(
    "router",
    decided,
    {
        "khdame":"khdame",
        "kber":"kber"
    })
graph.add_edge("khdame",END)
graph.add_edge("kber",END)

app=graph.compile()
result=app.invoke({"age":23,"name":"amir","final":""})

print(result["final"])