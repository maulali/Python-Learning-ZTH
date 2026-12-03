from langchain_groq import ChatGroq, chat_models
from dotenv import load_dotenv



load_dotenv()

model = ChatGroq(model="openai/gpt-oss-20b")

response = model.invoke("Hello")

print(response)