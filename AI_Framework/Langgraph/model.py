from langchain_groq import ChatGroq
from dotenv import load_dotenv


load_dotenv()


def llm():
    return ChatGroq(model="openai/gpt-oss-20b")

