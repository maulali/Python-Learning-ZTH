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
    search_type = "mmr",
    search_kwargs={
        "k": 3,
        "fetch_k": 10,
        "lambda_mult": 0.5
    }
    # k = Final documents   
    # fetch_k = Candidate documents     
    # lambda_mult	= Relevance/diversity balance

)

result = retriever.invoke("Tell me about Python Framework")

for doc in result:
    print(doc.page_content)