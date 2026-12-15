# from langchain_core.tools import tool
# from dotenv import load_dotenv

# load_dotenv()

# @tool
# def add(a: int, b: int) -> int:
#     """Add two integers together."""
#     return a + b


# @tool
# def get_discount_code(tier: str) -> str:
#     """Return a promo code for a customer tier (e.g., 'silver' or 'gold')."""
#     codes = {"silver": "SAVE10", "gold": "VIP25"}
#     return codes.get(tier.lower(), "WELCOME5")

# @tool
# def multi(a:int,b:int) ->int:
#     """Multiply two numbers"""
#     return a * b

# tools = [add, get_discount_code,multi]


# from langchain_openai import ChatOpenAI

# llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
# llm_with_tools = llm.bind_tools(tools)

# ai_msg = llm_with_tools.invoke("what is 5 * 5")
# print(ai_msg.tool_calls)

# import uuid

# thread1 = str(uuid.uuid4())
# thread2 = str(uuid.uuid4())

# while True:
#     user_input = input("Enter the input : ")
#     if user_input.lower().strip() in ['exit','by']:
#         break
#     if user_input.lower().strip() == "clear_chat":
#         thread3 = str(uuid.uuid4())
#         print(thread3)

# # print(thread1)
# # print(thread2)
# # print(thread3)




from langgraph.graph import StateGraph,START,END 
from typing import TypedDict
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI


load_dotenv()
model = ChatOpenAI(model="gpt-4o-mini")


class State(TypedDict):
    messages:str 
    result: str 
    
    
def first(state:State):
    
    topic = state['messages']
    
    prompt=f"""You are helpful assistent given answer on {topic}"""
    result = model.invoke(prompt)
    
    
    return {'messages':result.content}


def second(state:State):
    
    data = state['messages']
    prompt = f"""YOU are a sentence analyzer expert analyze the sentence and give me answer in positive or negative sentence content{data}"""
    
    result = model.invoke(prompt)
    
    return {'result':result.content}


graph = StateGraph(State)

graph.add_node("first",first)
graph.add_node("second",second)

graph.add_edge(START,"first")
graph.add_edge("first","second")
graph.add_edge("second",END)

app = graph.compile()

initial = {'messages':'Hello how are you'}

result = app.invoke(initial)

print(result['result'])