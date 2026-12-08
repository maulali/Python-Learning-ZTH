from langchain_classic.retrievers import ElasticSearchBM25Retriever
from langchain_openai import ChatOpenAI
from langchain_openai.embeddings import OpenAIEmbeddings
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_community.vectorstores import FAISS
from langchain_core.output_parsers import StrOutputParser
from langchain_classic.retrievers import EnsembleRetriever
from langchain_core.documents import Document
from langchain_community.retrievers import BM25Retriever


load_dotenv()

docs = [
    Document(page_content="Ali is good boy"),
    Document(page_content="ALi is now working at RNT"),
    Document(page_content="Maulali is Bad boy"),
    Document(page_content="Ali working as Python Developer Intern")
    
]

embeddings = OpenAIEmbeddings()

db = FAISS.from_documents(docs,embeddings)

# BM25 search
bm25 = BM25Retriever.from_documents(docs)
bm25.k = 3


# semantic search
semantic = db.as_retriever(search_kwargs={'k':3})

hybrid = EnsembleRetriever(retrievers=[bm25,semantic],weights=[0.5,0.5])

result = hybrid.invoke("Give me about ali")

for doc in result:
    print(doc.page_content)






