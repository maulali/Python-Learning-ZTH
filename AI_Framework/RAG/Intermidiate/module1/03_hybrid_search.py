from langchain_community.retrievers import BM25Retriever
from langchain_classic.retrievers import EnsembleRetriever
from langchain_core.documents import Document
from langchain_community.vectorstores import FAISS
from langchain_openai.embeddings import OpenAIEmbeddings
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

# BM25 search
bm25 = BM25Retriever.from_documents(docs)
bm25.k = 3 

# sementic search
semantic = db.as_retriever(search_kwargs={'k':3})


# hybrid search
hybrid = EnsembleRetriever(retrievers = [bm25,semantic],weights=[0.5,0.5])
"""
BM25 = 50% weight
Semantic = 50% weight

"""

result = hybrid.invoke("Explain Django Frameworks")

for doc in result:
    print(doc.page_content)
 




