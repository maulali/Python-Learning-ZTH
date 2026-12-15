import json
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_community.retrievers import BM25Retriever
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from langchain_groq import ChatGroq
from langchain_huggingface import HuggingFaceEmbeddings

load_dotenv()

model = ChatGroq(model="openai/gpt-oss-20b")
embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

# 1. Basic RAG setup (Handbook)
handbook_docs = [
    Document(page_content="Minimum 75% attendance exam ke liye zaroori hai."),
    Document(page_content="Medical leave ke liye doctor certificate 3 din mein submit karna hota hai."),
]
handbook_vectorstore = FAISS.from_documents(handbook_docs, embeddings)
handbook_retriever = handbook_vectorstore.as_retriever(search_kwargs={"k": 3})

# 2. Hybrid RAG setup (Error Codes: BM25 + FAISS Retriever)
error_docs = [
    Document(page_content="ERR-101: Wi-Fi auth failed. Router restart karein aur MAC address check karein."),
    Document(page_content="ERR-502: Portal timeout. Peak hours ke baad retry karein."),
]
bm25 = BM25Retriever.from_documents(error_docs)
bm25.k = 2

error_faiss = FAISS.from_documents(error_docs, embeddings)
error_retriever = error_faiss.as_retriever(search_kwargs={"k": 3})


@tool
def search_handbook(query: str) -> str:
    """Search the student handbook for rules regarding attendance, exams, and medical leave."""
    docs = handbook_retriever.invoke(query)
    return "\n".join(d.page_content for d in docs)


@tool
def search_error_docs(query: str) -> str:
    """Look up specific technical error codes (like ERR-101 or ERR-502) and their troubleshooting steps."""
    b_docs = bm25.invoke(query)
    v_docs = error_retriever.invoke(query)
    unique = {d.page_content: d for d in (b_docs + v_docs)}.values()
    return "\n".join(d.page_content for d in unique)


@tool
def check_course_prereq(course_code: str) -> str:
    """Check the prerequisite course and credit count for a given course code (e.g., ML-201, PY-101)."""
    catalog = {
        "ML-201": {"prereq": "PY-101", "credits": 4},
        "PY-101": {"prereq": "None", "credits": 3},
    }
    key = str(course_code or "").strip().upper()
    return json.dumps(catalog.get(key, {"error": "Course Not Found"}), ensure_ascii=False)


tools = [search_handbook, search_error_docs, check_course_prereq]
agent = create_agent(model=model, tools=tools)

if __name__ == "__main__":
    response = agent.invoke(
        {"messages": [("user", "What is the prerequisite for ML-201, and what should I do if I get ERR-502?")]}
    )
    print(response["messages"][-1].content)