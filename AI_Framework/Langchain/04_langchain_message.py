from langchain_groq import ChatGroq
from langchain.messages import AIMessage,HumanMessage,SystemMessage
from dotenv import load_dotenv

load_dotenv()
model = ChatGroq(model="openai/gpt-oss-20b")

system_msg = SystemMessage("You are a helpful assistent")
human_msg = HumanMessage("Hello How are you?")

messages = [system_msg,human_msg]

response = model.invoke(messages)

from langchain.messages import SystemMessage, HumanMessage, AIMessage

messages = [
    SystemMessage("You are a poetry expert"),
    HumanMessage("Write a haiku about spring"),
    AIMessage("Cherry blossoms bloom...")
]
response = model.invoke(messages)
print(response.usage_metadata)