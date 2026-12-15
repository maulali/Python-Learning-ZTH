# from langgraph.graph import START,StateGraph,END
# from langgraph.types import Command,interrupt
# from typing import TypedDict
# from langgraph.checkpoint.memory import InMemorySaver


# class State(TypedDict):
    
#     name:str
#     amount:int 
#     permission:str
#     message:str
    
    
# # rounter    
# def router(state:State):
    
#     approval = interrupt({'question':'Do you approve this (yes/no) : ','permission':state['permission']})
    
#     name = state['name']
#     if approval.lower() == 'yes':
#         return Command(
#             update={'permission':'YES','message':f'Money sent to the {name}!'},
#             goto='success_node'
#         )
    
    
#     elif approval.lower() == 'no':
#        return Command(
#            update={'message':f'Money Not Sent to {name} becouse you permission is denied'},
#            goto='fail_node'
#        ) 
       
#     else:
        
#         return Command(
#             update={'message':'Invalid '},
#             goto= 'fail_node'
#         )


# #success
# def success_node(state:State):
    
#     return {'message':state['message']}


# #fail
# def fail_node(state:State):
#     return {'message':state['message']}



# graph = StateGraph(State)

# graph.add_node('a',router)
# graph.add_node('b',success_node)
# graph.add_node('c',fail_node)

# graph.add_edge(START,'a')
# graph.add_edge('b',END)
# graph.add_edge('c',END)


# config = {'configurable':{'thread_id':'user1'}}

# checkpointer = InMemorySaver()
# workflow = graph.compile(checkpointer=checkpointer)

# initial = {'name':'ali','permission':'','amount':1000,'message':''}

# result = workflow.invoke(initial,config=config)


# approval = input("\nDo you approve? (yes/no): ").strip().lower()


# final_result = workflow.invoke(Command(resume=approval),config=config)



# print("="*100)
# print(f"Message : {result['message']}")
# print(f"Amount : {result['amount']}")





from langgraph.graph import START, StateGraph, END
from langgraph.types import Command, interrupt
from typing import TypedDict
from langgraph.checkpoint.memory import InMemorySaver


class State(TypedDict):
    name: str
    amount: int
    permission: str
    message: str


# Router
def router(state: State):

    approval = interrupt({
        "question": "Do you approve this payment?",
        "name": state["name"],
        "amount": state["amount"]
    })

    name = state["name"]

    if approval.lower() == "yes":

        return Command(
            update={
                "permission": "YES",
                "message": f"Money sent to {name}!"
            },
            goto="success_node"
        )

    elif approval.lower() == "no":

        return Command(
            update={
                "permission": "NO",
                "message": f"Money NOT sent to {name}. Permission denied."
            },
            goto="fail_node"
        )

    else:
        return Command(
            update={
                "message": "Invalid option. Please enter yes or no."
            },
            goto="fail_node"
        )


# Success
def success_node(state: State):

    return {
        "message": state["message"]
    }


# Fail
def fail_node(state: State):

    return {
        "message": state["message"]
    }


# Build Graph
graph = StateGraph(State)

graph.add_node("router", router)
graph.add_node("success_node", success_node)
graph.add_node("fail_node", fail_node)

graph.add_edge(START, "router")
graph.add_edge("success_node", END)
graph.add_edge("fail_node", END)


# Checkpointer
checkpointer = InMemorySaver()

workflow = graph.compile(checkpointer=checkpointer)


# Initial State
initial = {
    "name": "ali",
    "permission": "",
    "amount": 1000,
    "message": ""
}

config = {
    "configurable": {
        "thread_id": "user1"
    }
}


# First Execution: Graph pauses at interrupt
result = workflow.invoke(initial, config=config)

print("\n", "=" * 60)
print("PAYMENT APPROVAL REQUIRED")
print(result["__interrupt__"])


# Get Human Input
approval = input("\nDo you approve? (yes/no): ").strip().lower()

while approval not in ["yes", "no"]:
    approval = input("Invalid input! Enter yes or no: ").strip().lower()


# Resume Graph
final_result = workflow.invoke(
    Command(resume=approval),
    config=config
)


# Final Output
print("\n", "=" * 60)
print("FINAL RESULT")
print("Name:", final_result["name"])
print("Amount:", final_result["amount"])
print("Permission:", final_result["permission"])
print("Message:", final_result["message"])
