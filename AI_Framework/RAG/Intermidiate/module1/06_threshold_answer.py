from langchain_community.retrievers import BM25Retriever
from langchain_classic.retrievers import EnsembleRetriever
from langchain_core.documents import Document
from langchain_community.vectorstores import FAISS
from langchain_openai.embeddings import OpenAIEmbeddings
from dotenv import load_dotenv


load_dotenv()

docs = [

    Document(page_content = "Python is used in ML."),
    Document(page_content = "Python is used in AI."),
    Document(page_content = "Python is used in Data science."),
    Document(page_content = "Django is used in Web developement.")
]

embeddings = OpenAIEmbeddings()
db = FAISS.from_documents(docs,embeddings)

retriever = db.as_retriever(
    search_type="similarity_score_threshold",
    search_kwargs={
        "score_threshold": 0.80
    }
)


result = retriever.invoke("What is Python?")

for doc in result:
    print(doc.page_content)