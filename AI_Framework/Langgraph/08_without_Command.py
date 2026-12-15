from typing import TypedDict
from langgraph.graph import StateGraph,START,END 



class State(TypedDict):
    name:str
    age:int 
    
    
def node_a(state:State):
    return {'name':'maulali amir shaikh'}

def node_b(state:State):
    
    return {'age':state['age']}

graph = StateGraph(State)

graph.add_node('a',node_a)
graph.add_node('b',node_b)

graph.add_edge(START,"a")
graph.add_edge("a","b")
graph.add_edge("b",END)

workflow = graph.compile()

initial = {'age':22}
result = workflow.invoke(initial)

print(result)


