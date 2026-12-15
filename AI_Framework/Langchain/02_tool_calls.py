from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.tools import tool

load_dotenv()



@tool
def add(a:int,b:int):
    
    """Add two numbers"""
    
    return a+b

llm = ChatOpenAI(model="gpt-4o-mini")

llm_with_tools = llm.bind_tools([add])

result = llm_with_tools.invoke("Calculate 100+400")

print(result.tool_calls)    