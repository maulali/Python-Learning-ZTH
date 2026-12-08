from langchain_openai.embeddings import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from dotenv import load_dotenv

load_dotenv()

embeddings = OpenAIEmbeddings()

documents = [
    Document(page_content="Django is a Python web framework."),
    Document(page_content="FastAPI is used to build APIs."),
    Document(page_content="Python is a programming language.")
]

vector_db = FAISS.from_documents(
    documents,
    embeddings
)

question = "What is Django?"

results = vector_db.similarity_search(question,k=3)

for doc in results:
    print(doc.page_content)