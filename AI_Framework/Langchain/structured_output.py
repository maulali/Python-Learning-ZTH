# """
# In LangChain, structured output refers to the practice of having language models return responses in a well-defined data format (for example, JSON), rather than free-form text. This makes the model output easier to parse and work with programmatically.

# """

# from typing import TypedDict

# class person(TypedDict):
#     name:str
#     age:int
    
# # new_person:person = {'name':'ali','age':22}

# # print(new_person)



# from langchain_groq import ChatGroq, chat_models
# from dotenv import load_dotenv



# load_dotenv()

# model = ChatGroq(model="openai/gpt-oss-20b")

# response = model.invoke("Hello")

# # print(response.content)




from langgraph.graph import StateGraph, START, END
from typing import TypedDict, Literal


# 1. Define State
class State(TypedDict):
    name: str
    marks: int
    percentage: float
    result: str


# 2. Create Graph
graph = StateGraph(State)


# 3. Node 1: Student Details
def get_student_details(state: State):

    print("Student:", state["name"])
    print("Marks:", state["marks"])

    return {}


# 4. Node 2: Calculate Percentage
def calculate_percentage(state: State):

    percentage = (state["marks"] / 100) * 100

    return {"percentage": percentage}


# 5. Node 3: Distinction
def distinction(state: State):

    return {
        "result": "Distinction - Excellent Performance!"
    }


# 6. Node 4: Pass
def pass_student(state: State):

    return {
        "result": "Pass - Good Performance!"
    }


# 7. Node 5: Fail
def fail_student(state: State):

    return {
        "result": "Fail - Needs Improvement!"
    }


# 8. Conditional Function
def check_result(state: State) -> Literal[
    "distinction",
    "pass_student",
    "fail_student"
]:

    if state["percentage"] >= 75:
        return "distinction"

    elif state["percentage"] >= 40:
        return "pass_student"

    else:
        return "fail_student"


# 9. Add Nodes
graph.add_node("get_student_details", get_student_details)
graph.add_node("calculate_percentage", calculate_percentage)
graph.add_node("distinction", distinction)
graph.add_node("pass_student", pass_student)
graph.add_node("fail_student", fail_student)


# 10. Add Edges
graph.add_edge(START, "get_student_details")

graph.add_edge(
    "get_student_details",
    "calculate_percentage"
)


# 11. Conditional Edges
graph.add_conditional_edges(
    "calculate_percentage",
    check_result
)


# 12. Connect all result nodes to END
graph.add_edge("distinction", END)
graph.add_edge("pass_student", END)
graph.add_edge("fail_student", END)


# 13. Compile Workflow
workflow = graph.compile()


# 14. Initial State
initial_state = {
    "name": "Amir",
    "marks": 85
}


# 15. Execute Workflow
final_result = workflow.invoke(initial_state)


# 16. Print Output
print("\nFinal Student Result:")
print(final_result)
