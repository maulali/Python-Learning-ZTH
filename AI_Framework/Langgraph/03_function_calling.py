from langgraph.graph import START,END,StateGraph
from typing import TypedDict,Literal

class State(TypedDict):
    name:str
    marks:int
    percentage:float
    result:str
    
    
    
def student_details(state:State):
    
    name = state['name']
    name = state['marks']
    
    return {}

def calculate_percentage(state:State):
    percentage = (state['marks'] /100)*100
    
    return {'percentage':percentage}


def destinction(state:State):
    
    return {'result':'excellance'}


def pass_student(state:State):
    return {'result':'pass'}

def fail_student(state:State):
    
    return {'result':'fail'}

def condition(state:State) ->Literal['destinction','pass_student','fail_student']:
    if state['percentage'] >=75:
        return 'destinction'
    
    elif state['percentage']>=45:
        return 'pass_student'
    
    else:
        return 'fail_student'
    
    
graph = StateGraph(State)

graph.add_node('student_details',student_details)
graph.add_node('calculate_percentage',calculate_percentage)
graph.add_node('destinction',destinction)
graph.add_node('pass_student',pass_student)
graph.add_node('fail_student',fail_student)


graph.add_edge(START,'student_details')
graph.add_edge('student_details','calculate_percentage')
graph.add_conditional_edges('calculate_percentage',condition)
graph.add_edge('destinction',END)
graph.add_edge('pass_student',END)
graph.add_edge('fail_student',END)


workflow = graph.compile()

initial_state = {"name": "Maulali","marks": 85}

final_result = workflow.invoke(initial_state)

print("\nFinal Student Result ")
print(final_result)