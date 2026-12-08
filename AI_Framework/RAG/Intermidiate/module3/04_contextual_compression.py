from langchain_classic.retrievers import ContextualCompressionRetriever
from langchain_classic.retrievers.document_compressors import LLMChainExtractor
from langchain_openai.embeddings import OpenAIEmbeddings
from langchain_openai import ChatOpenAI
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from dotenv import load_dotenv

load_dotenv()

embeddings = OpenAIEmbeddings()
llm = ChatOpenAI(model='gpt-4o-mini')

documents = [
    Document(page_content="Django is a Python web framework."),
    Document(page_content="FastAPI is used to build APIs."),
    Document(page_content="Python is a programming language.")
]

vector_db = FAISS.from_documents(
    documents,
    embeddings
)

base_retriever = vector_db.as_retriever(search_kwargs={"k": 5})

compressor = LLMChainExtractor.from_llm(llm)

compression_retriever = ContextualCompressionRetriever(base_compressor=compressor,base_retriever=base_retriever)

question = input("Enter the question : ")

compressed_docs = compression_retriever.invoke(question)

for doc in compressed_docs:
    print(doc.page_content)