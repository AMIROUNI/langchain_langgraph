from langgraph.graph import END ,START ,StateGraph
from typing import TypedDict 



class AgentState(TypedDict):
    tmp: int
    
    
def should_stop_now(state:AgentState )-> str:
    if state["tmp"]== 5:
        return  "exit"
    return "loop"


def plus(state:AgentState)->AgentState:
    state["tmp"]=state["tmp"]+1
    print(f"you now can work tmp now in  { state["tmp"]} stop when 5 ")
    return state


graph=StateGraph(AgentState)
graph.add_node("plus",plus)
graph.add_edge(START,"plus")
graph.add_conditional_edges(
    "plus",
    should_stop_now,
    {
     "loop":"plus"  ,
     "exit": END 
    }
    
)


app= graph.compile()

result=app.invoke({"tmp":0})
