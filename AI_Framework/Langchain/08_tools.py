from langchain_core.prompts import FewShotPromptTemplate,ChatPromptTemplate,PromptTemplate
from langchain_groq import ChatGroq
from langchain.tools import tool
from langchain.agents import create_agent
from dotenv import load_dotenv


load_dotenv()
model = ChatGroq(model="openai/gpt-oss-20b")
@tool
def calculator(a:int,b:int) ->int:
    """Add two numbers."""
    return a+b

@tool
def weather(city:str)->str:
    
    """Get weather information for a city."""
    return f"The weather in {city} is sunny."

tools = [calculator,weather]

agent = create_agent(
    model=model,
    tools=tools,
    system_prompt="You are a helpful assistant. Use tools when required."
)
response = agent.invoke({
    "messages": [
        {"role": "user", "content": "What is 10 + 20?"}
    ]
})

print(response)

