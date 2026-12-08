from langchain_classic.retrievers import ParentDocumentRetriever
from langchain_classic.storage import InMemoryStore
from langchain_community.vectorstores import FAISS
from langchain_openai.embeddings import OpenAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
from langchain_openai.embeddings import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from dotenv import load_dotenv

load_dotenv()

embeddings = OpenAIEmbeddings()

documents = [
    Document(
        page_content="""
        Django is a Python web framework.
        It provides ORM for database operations.
        Django also provides authentication.
        It follows MVT architecture.
        Django has a built-in admin panel.
        """
    ),

    Document(
        page_content="""
        FastAPI is a Python framework.
        It is used to build REST APIs.
        FastAPI supports asynchronous programming.
        """
    )
]
vector_db = FAISS.from_documents(
    documents,
    embeddings
)

parent_splitter = RecursiveCharacterTextSplitter(chunk_size=500,chunk_overlap=50)
child_splitter = RecursiveCharacterTextSplitter (chunk_size=100,chunk_overlap=20)

store = InMemoryStore()

retriever = ParentDocumentRetriever(
    vectorstore = vector_db,
    docstore=store,
    child_splitter=child_splitter,
    parent_splitter=parent_splitter
    
)

retriever.add_documents(documents)

question = input("Enter your question: ")

results = retriever.invoke(question)

for doc in results:
    print("\nParent Document:")
    print(doc.page_content)
