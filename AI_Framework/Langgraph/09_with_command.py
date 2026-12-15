
# from typing import TypedDict
# from langgraph.graph import StateGraph, START, END
# from langgraph.types import Command


# # 1. Define State
# class StudentState(TypedDict):
#     name: str
#     marks: int
#     result: str
#     message: str


# # 2. Router Node using Command
# def check_result(state: StudentState):

#     print("\nChecking student result...")

#     if state["marks"] >= 35:

#         return Command(
#             update={"result": "Pass","message": "Congratulations! You passed."},
#             goto="pass_node"
#         )

#     else:

#         return Command(
#             update={"result": "Fail","message": "Sorry! You failed."},
#             goto="fail_node"
#         )


# # 3. Pass Node
# def pass_node(state: StudentState):

#     print("\nPASS NODE EXECUTED")

#     return {"message": state["message"]}


# # 4. Fail Node
# def fail_node(state: StudentState):

#     print("\nFAIL NODE EXECUTED")

#     return { "message": state["message"] }


# # 5. Create Graph
# builder = StateGraph(StudentState)


# # 6. Add Nodes
# builder.add_node("check_result", check_result)
# builder.add_node("pass_node", pass_node)
# builder.add_node("fail_node", fail_node)


# # 7. Add Edges
# builder.add_edge(START, "check_result")

# builder.add_edge("pass_node", END)
# builder.add_edge("fail_node", END)


# # 8. Compile Graph
# graph = builder.compile()


# # 9. Input
# initial_state = {
#     "name": "Maulali",
#     "marks": 75,
#     "result": "",
#     "message": ""
# }


# # 10. Execute Graph
# final_result = graph.invoke(initial_state)


# # 11. Print Final State
# print("\n========== FINAL RESULT ==========")

# print("Name:", final_result["name"])
# print("Marks:", final_result["marks"])
# print("Result:", final_result["result"])
# print("Message:", final_result["message"])



from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.types import Command


# 1. Define State
class State(TypedDict):
    name: str
    age: int
    message:str




# routing node

def router(state:State):
    
    if state['age'] > 18 :
        return Command(
            update={'message':'You Can Drive Your Age is Eligible!'},
            goto='drive_node'
            
        )

    else:
        return Command(
            update={'message':'You cant drive becouse your age is not eligible'},
            goto='not_drive_node'
        )


# drive

def drive_node(state:State):
    
    return {'message':state['message']}


#not drive
def not_drive_node(state:State):
    return {'message':state['message']}



graph = StateGraph(State)

graph.add_node("a",router)
graph.add_node("b",drive_node)
graph.add_node("c",not_drive_node)


graph.add_edge(START,'a')
graph.add_edge('b',END)
graph.add_edge('c',END)


workflow = graph.compile()


initial = {'age':12}

result = workflow.invoke(initial)

print("="*100)
print(result['age'])
print(result['message'])