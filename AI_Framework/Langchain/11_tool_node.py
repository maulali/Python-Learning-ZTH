from langchain_openai import ChatOpenAI
from langgraph.prebuilt import ToolNode
from langchain.tools import tool
from dotenv import load_dotenv


load_dotenv()

llm = ChatOpenAI(model="gpt-4o-mini")

@tool
def add(a:int,b:int) ->int:
    """Add two numbers"""
    return a + b

@tool
def sub(a:int,b:int) ->int:
    """Subtract two numbers"""
    return a - b

@tool
def mul(a:int,b:int) ->int:
    """Multiply two numbers"""
    return a - b

tools = [add,sub,mul]

llm_tools = llm.bind_tools(tools)

result = llm_tools.invoke("what is 55 + 55")

print(result.tool_calls)

