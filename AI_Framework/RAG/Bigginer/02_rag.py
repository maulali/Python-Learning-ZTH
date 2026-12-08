from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq
from langchain_community.embeddings import HuggingFaceEmbeddings
from dotenv import load_dotenv

load_dotenv()

docs = [
    Document(
        page_content="Python lists are ordered and mutable; tuples are ordered and immutable.",
        metadata={"topic": "python", "source": "python_basics.md"},
    ),
    Document(
        page_content="SQL WHERE filters rows before grouping; HAVING filters groups after GROUP BY.",
        metadata={"topic": "sql", "source": "sql_notes.md"},
    ),
]

embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
vectorstore = FAISS.from_documents(docs, embeddings)

# Filter to SQL documents only
retriever = vectorstore.as_retriever(
    search_kwargs={"k": 2, "filter": {"topic": "sql"}}
)

question = "What is the difference between WHERE and HAVING?"
retrieved_docs = retriever.invoke(question)

context = "\n\n".join(f" {d.page_content}" for d in retrieved_docs)

llm = ChatGroq(model="gpt-4o-mini", temperature=0)
prompt = ChatPromptTemplate.from_template(
    "Answer using the context and cite the tag for every claim.\n"
    "Context:\n{context}\n\n"
    "Question: {question}"
)

response = (prompt | llm).invoke({"context": context, "question": question})
print(response.content)