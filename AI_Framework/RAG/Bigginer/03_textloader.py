from langchain_openai import ChatOpenAI
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_openai.embeddings import OpenAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_community.vectorstores import FAISS
from langchain_community.document_loaders import PyPDFLoader,TextLoader


load_dotenv()

model = ChatOpenAI(model="gpt-4o-mini")

#loads docs
loader = TextLoader("RAG/notes.txt",encoding='utf-8')
docs = loader.load()

# splitt
spliter = RecursiveCharacterTextSplitter(chunk_size=300,chunk_overlap=50)
chunks = spliter.split_documents(docs)

# embeddings
embeddings = OpenAIEmbeddings()

# store in vectoreDB
vectorstores = FAISS.from_documents(chunks,embeddings)

# retrive
retriver = vectorstores.as_retriever()

chains = retriver | model | StrOutputParser()

# pass to llm
response = chains.invoke("What is My name")

print(response)


# final response