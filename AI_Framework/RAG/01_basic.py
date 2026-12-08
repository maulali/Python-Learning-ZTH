import os
from langchain_community.document_loaders import TextLoader
from langchain_community.vectorstores import FAISS
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_groq import ChatGroq
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

# 1. Create sample notes
with open("notes.txt", "w", encoding="utf-8") as f:
    f.write(
        "LangGraph uses StateGraph, nodes, edges, and checkpointers to manage stateful workflows.\n"
        "FAISS is an in-memory vector index useful for fast local similarity search.\n"
        "Chunk overlap keeps context from getting cut off between adjacent text chunks."
    )

# 2. Load and split
docs = TextLoader("notes.txt", encoding="utf-8").load()
splitter = RecursiveCharacterTextSplitter(chunk_size=150, chunk_overlap=30)
chunks = splitter.split_documents(docs)

# 3. Free local embeddings + FAISS vector store
embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
vectorstore = FAISS.from_documents(chunks, embeddings)
retriever = vectorstore.as_retriever(search_kwargs={"k": 2})

# 4. Groq LLM + RAG chain
llm = ChatGroq(model="openai/gpt-oss-20b", temperature=0)
prompt = ChatPromptTemplate.from_template(
    "Answer using ONLY the context below.\n"
    "Context:\n{context}\n\n"
    "Question: {question}"
)

def format_docs(docs):
    return "\n\n".join(d.page_content for d in docs)

rag_chain = (
    {"context": retriever | format_docs, "question": RunnablePassthrough()}
    | prompt
    | llm
    | StrOutputParser()
)

print(rag_chain.invoke("How does chunk overlap help in RAG?"))