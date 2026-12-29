from typing import Dict, TypedDict
from langgraph.graph import StateGraph 
import math

class AgentState(TypedDict):
    values: list[int]
    operations: str
    result: int
    
def hello(state: AgentState) -> AgentState :
    """make a hello messeage for someone"""
    if state["operations"]== "+" :
       state["result"]=sum(state["values"])
    elif state["operations"]== "*" :
        state["result"]=  math.prod(state["values"])  
        
    return state
    
graph = StateGraph(AgentState) 

graph.add_node("greeter", hello)

graph.set_entry_point("greeter")
graph.set_finish_point("greeter")

app= graph.compile()

result= app.invoke({"values": [3,2,7],"operations":"*","result":5})
print(result["result"])
