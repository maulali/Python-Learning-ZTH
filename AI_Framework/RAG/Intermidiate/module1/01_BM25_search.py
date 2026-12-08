from langchain_core.documents import Document
from langchain_community.retrievers import BM25Retriever


docs = [
    Document(page_content="Python is a programming language"),
    Document(page_content="Django is a Python framework"),
    Document(page_content="LangChain builds AI applications"),
    Document(page_content="We are ali")
    
]

retriver = BM25Retriever.from_documents(docs)

retriver.k = 2

results = retriver.invoke("What is my name")

for doc in results:
    
    print(doc.page_content)
    


    