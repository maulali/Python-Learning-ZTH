from langchain_groq import ChatGroq
from langchain.messages import AIMessage,HumanMessage,SystemMessage
from dotenv import load_dotenv

load_dotenv()
model = ChatGroq(model="openai/gpt-oss-20b")

prompt = f"""What is AI and ML"""
# print(model.invoke(prompt).content)

for data in model.stream(prompt):
    print(data.content,end="",flush=True)