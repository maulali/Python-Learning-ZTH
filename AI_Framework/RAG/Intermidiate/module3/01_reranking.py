from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_openai import ChatOpenAI
from langchain_openai.embeddings import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document

from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI(model='gpt-4o-mini')

docs = [

    Document(page_content = "Python is used in ML."),
    Document(page_content = "Python is used in AI."),
    Document(page_content = "Python is used in Data science."),
    Document(page_content = "Django is used in Web developement.")
]

embeddings = OpenAIEmbeddings()

db = FAISS.from_documents(docs,embeddings)


from sentence_transformers import CrossEncoder

# Load reranker model
reranker = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")

question = input("Enter question: ")

# Step 1: Retrieve initial documents
docs = db.similarity_search(question,k=5)

# Step 2: Create question-document pairs
pairs = [[question, doc.page_content] for doc in docs]

# Step 3: Calculate relevance scores
scores = reranker.predict(pairs)

# Step 4: Sort documents by score
ranked_docs = sorted(zip(docs, scores),key=lambda x: x[1],reverse=True)

# Step 5: Print top 3 documents
for doc, score in ranked_docs[:3]:
    print("\nScore:", round(float(score), 4))
    print("Document:", doc.page_content)