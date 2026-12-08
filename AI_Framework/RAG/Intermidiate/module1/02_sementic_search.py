from langchain_community.vectorstores import FAISS
from langchain_openai.embeddings import OpenAIEmbeddings
from langchain_core.documents import Document
from dotenv import load_dotenv

load_dotenv()


docs = [
    Document(page_content="Python is a programming language"),
    Document(page_content="Django is a Python framework"),
    Document(page_content="Machine Learning is part of AI"),
    Document(page_content="Fast API is a Used In Python Development")
]

embeddings = OpenAIEmbeddings()

db = FAISS.from_documents(docs,embeddings)

results = db.similarity_search("Tell me about Python Developement",k=2)

for doc in results:
    
    print(doc.page_content)
