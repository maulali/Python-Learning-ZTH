from langchain_huggingface import HuggingFaceEmbeddings
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage
from langchain_community.vectorstores import FAISS 
from langgraph.prebuilt import create_react_agent
from langchain_core.documents import Document
from langchain_community.retrievers import BM25Retriever

from langchain.tools import tool
from dotenv import load_dotenv

load_dotenv()

model = ChatGroq(model='openai/gpt-oss-20b')
embeddings = HuggingFaceEmbeddings(model_name='sentence-transfromer/all-MiniLM-L6-V2')


handbook_docs = [
    Document(page_content="Minimum 75% attendance exam ke liye zaroori hai."),
    Document(page_content="Medical leave ke liye doctor certificate 3 din mein submit karna hota hai."),
]

handbook_stores = FAISS.from_documents(handbook_docs,embeddings)
handbook_retriever = handbook_stores.as_retriever(search_kwargs={'k':3})

error_docs = [
    Document(page_content="ERR-101: Wi-Fi auth failed. Router restart karein aur MAC address check karein."),
    Document(page_content="ERR-502: Portal timeout. Peak hours ke baad retry karein."),
]
bm25 = BM25Retriever.from_documents(error_docs)
bm25.k = 2

error_faiss = FAISS.from_documents(error_docs,embeddings)
error_retriever = error_faiss.as_retriever(search_kwargs={"k": 3})


@tool 
def search_handbook(query:str)-> str:
    """Search the student handbook for rules regarding attendance, exams, and medical leave."""
    docs = handbook_retriever.invoke(query)
    return "\n".join(d.page_content for d in docs)

@tool
def search_error_docs(query:str) ->str:
    
    """Check the prerequisite course and credit count for a given course code (e.g., ML-201, PY-101)."""
    bm25 = bm25.invoke(query)
    error_docs = error_retriever.invoke(query)
    unique = {d.page_content: d for d in (bm25 + error_docs)}.values()
    return "\n".join(d.page_content for d in unique)

