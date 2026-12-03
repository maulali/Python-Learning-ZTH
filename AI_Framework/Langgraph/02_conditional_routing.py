from langgraph.graph import StateGraph,START,END
from langgraph.checkpoint.memory import InMemorySaver
from typing  import TypedDict,Annotated,Literal
from model import llm


model =llm()

class State(TypedDict):
    prompt:str
    prompt_analysis:str
    a:float
    b:float
    result:float
    
   
    
def prompt_analyzer(state:State):
    input = state['prompt']
    prompt = f"""
    
    You are a helpful assistent so analyze {input} given prompt 
    and tell me which calculation operation
    wants to perform user and give me only that word
    
    """
    
    result = model.invoke(prompt)
    return {'prompt_analysis':result.content}
    
    
    
def Addition(state:State): 
    return {'result':state['a']+state['b']}

def Multiplication(state:State):
    return {'result':state['a']*state['b']}

def Substraction(state:State):
    return {'result':state['a']-state['b']}

def Division(state:State):
    return {'result':state['a']/state['b']}



def router(state:State) -> Literal['Addition','Multiplication','Substraction','Division']:
    
    if state['prompt_analysis'].strip().lower() == 'addition':
        return "Addition"
    
    elif state['prompt_analysis'].strip().lower() == 'multiplication':
        return "Multiplication"
    
    elif state['prompt_analysis'].strip().lower() == 'substraction':
        return "Substraction"
    
    elif state['prompt_analysis'].strip().lower() == 'division':
        return "Division"
    
graph = StateGraph(State)

graph.add_node("prompt_analyzer",prompt_analyzer)
graph.add_node("Addition",Addition)
graph.add_node("Multiplication",Multiplication)
graph.add_node("Substraction",Substraction)
graph.add_node("Division",Division)



graph.add_edge(START,"prompt_analyzer")
graph.add_conditional_edges("prompt_analyzer",router)
graph.add_edge("Addition",END)
graph.add_edge("Multiplication",END)
graph.add_edge("Substraction",END)
graph.add_edge("Division",END)
          
          
          
workflow = graph.compile()
initial_state = {"prompt":"I given two values so make multiplicti","a":55,"b": 85}

response = workflow.invoke(initial_state)

print(response)
    

