
from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.types import interrupt, Command
from langgraph.checkpoint.memory import InMemorySaver


# 1. State
class State(TypedDict):
    message: str
    approved: bool


# 2. First Node
def agent(state: State):

    print("Agent: I want to perform an action.")

    return {"message": "Send an email"}


# 3. HITL Node
def human_approval(state: State):

    answer = interrupt("Do you approve this action?")

    return {"approved": answer}


# 4. Final Node
def execute_action(state: State):

    if state["approved"]:
        print("Action executed successfully!")
    else:
        print("Action rejected!")

    return {}


# 5. Build Graph
graph = StateGraph(State)

graph.add_node("agent", agent)
graph.add_node("human_approval", human_approval)
graph.add_node("execute_action", execute_action)

graph.add_edge(START, "agent")
graph.add_edge("agent", "human_approval")
graph.add_edge("human_approval", "execute_action")
graph.add_edge("execute_action", END)

# Checkpointer
memory = InMemorySaver()

app = graph.compile(checkpointer=memory)


# 6. Run Agent
config = {
    "configurable": {
        "thread_id": "1"
    }
}

initial_state = {
    "message": "",
    "approved": False
}

result = app.invoke(initial_state, config)

# Human approval
if "__interrupt__" in result:

    question = result["__interrupt__"][0].value

    print("\nHuman Approval Required:")
    print(question)

    choice = input("Approve? (yes/no): ").lower()

    approved = choice == "yes"

    # Resume workflow
    result = app.invoke(
        Command(resume=approved),
        config
    )
