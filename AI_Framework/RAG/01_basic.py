from dotenv import load_dotenv
from langchain_community.document_loaders import TextLoader
from langchain_community.vectorstores import FAISS
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_groq import ChatGroq
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

load_dotenv()

# # 1. Load the text file
# loader = TextLoader("AI_Framework\RAG\notes.txt", encoding="utf-8")
# documents = loader.load()

from pathlib import Path

notes_path = Path(__file__).parent / "notes.txt"
loader = TextLoader(str(notes_path), encoding="utf-8")
documents = loader.load()

# 2. Split into chunks
text_splitter = RecursiveCharacterTextSplitter(chunk_size=300,chunk_overlap=50,)
chunks = text_splitter.split_documents(documents)

# 3. Local embeddings via HuggingFace Sentence Transformers
embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

vectorstore = FAISS.from_documents(chunks, embeddings)
retriever = vectorstore.as_retriever(search_kwargs={"k": 2})

# 4. Grounded prompt + Groq LLM
prompt = ChatPromptTemplate.from_template(
    """Answer the question using ONLY the provided context.
    If the answer is not in the context, say "I don't know based on the provided text."

Context:
{context}

Question:
{question}"""
)

llm = ChatGroq(model="openai/gpt-oss-20b",temperature=0,)


def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)


rag_chain = (
        {"context": retriever | format_docs, "question": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
        )


while True:
    
    user_input = input("Enter the Input : ")
    if user_input.strip().lower() in ['exit','by','close']:
        print("By")
        break
    
    answer =rag_chain.invoke(user_input)
    print("Question: ",user_input)
    print("Answer: ",answer)
    

# if __name__ == "__main__":
#     question = "When do production releases happen and who approves them?"
#     answer = rag_chain.invoke(question)
#     print("Question:", question)
#     print("Answer:", answer)