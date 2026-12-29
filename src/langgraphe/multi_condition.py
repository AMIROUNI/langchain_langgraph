from typing import Dict, TypedDict
from langgraph.graph import StateGraph ,START,END


class AgentState(TypedDict):
    number1: int
    number2: int
    number3: int
    number4: int
    operatons1: str
    operatons2: str
    finalNumber1: int
    finalNumber2: int
 
 
def add1(state:AgentState)->AgentState:
    state["finalNumber1"]=state["number1"]+state["number2"]
    return state 
 
 
def sub1(state:AgentState)->AgentState:
    state["finalNumber1"]=state["number1"]-state["number2"]
    return state 

def add2(state:AgentState)-> AgentState:
    """this to persent the user"""
    state["finalNumber2"]=state["number3"]+state["number4"]
    return state 

def sub2(state:AgentState)-> AgentState:
    state["finalNumber2"]=state["number3"]-state["number4"]
    return state 

def decided1(state: AgentState)-> str:
    if state['operatons1'] == "+" :
       return   "add1"
    elif state ['operatons1']=="-":
       return "sub1"
    return "add1"

def decided2(state: AgentState)-> str:
    if state['operatons2'] == "+" :
       return   "add2"
    elif state ['operatons2']=="-":
       return "sub2"
    return "add2"
graph=StateGraph(AgentState)
graph.add_node("add1",add1)
graph.add_node("add2",add2)
graph.add_node("sub1",sub1)
graph.add_node("sub2",sub2)
graph.add_node("router1",lambda state: state)
graph.add_node("router2",lambda state: state)

graph.add_edge(START,"router1")
graph.add_conditional_edges(
    "router1",
    decided1,
    {
       "add1":"add1" ,
       "sub1": "sub1"
    }
)
graph.add_edge("add1","router2")
graph.add_edge("sub1","router2")
graph.add_conditional_edges(
    "router2",
    decided2,
    {
       "add2":"add2" ,
       "sub2": "sub2"
    }
)

graph.add_edge("add2",END)
graph.add_edge("sub2",END)

app= graph.compile()


result= app.invoke({"number1":3,"number2":5,"number3":5,"number4":44,"finalNumber1":0,"finalNumber2":0
                    ,"operatons1":"+","operatons2":"-"})

print("------------------------------op1------------------------------")
print(result["finalNumber1"])
print("------------------------------------------------------------")


print("------------------------------op2------------------------------")
print(result["finalNumber2"])
print("------------------------------------------------------------")