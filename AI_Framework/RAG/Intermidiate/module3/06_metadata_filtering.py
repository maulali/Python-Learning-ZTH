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

from langchain_core.documents import Document

documents = [
    Document(
        page_content="Python is a programming language.",
        metadata={"category": "Programming", "year": 2024}
    ),

    Document(
        page_content="Django is a Python web framework.",
        metadata={"category": "Programming", "year": 2025}
    ),

    Document(
        page_content="Banking policies explain loan procedures.",
        metadata={"category": "Banking", "year": 2025}
    ),

    Document(
        page_content="Artificial Intelligence uses machine learning.",
        metadata={"category": "AI", "year": 2026}
    )
]

embeddings = OpenAIEmbeddings()

vector_db = FAISS.from_documents(
    documents,
    embeddings
)


question = "Explain Django"

results = vector_db.similarity_search(
    question,
    k=3,
    filter={"category": "Programming"}
)

for doc in results:
    print("\nDocument:", doc.page_content)
    print("Metadata:", doc.metadata)