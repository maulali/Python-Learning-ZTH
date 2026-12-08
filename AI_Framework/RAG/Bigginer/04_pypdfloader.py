from langchain_community.document_loaders import PyPDFLoader
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.output_parsers import StrOutputParser
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_openai.embeddings import OpenAIEmbeddings
from langchain_core.runnables import RunnablePassthrough
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()
loader = PyPDFLoader("RAG/Personal_Knowledge.pdf")

docs = loader.load()

model = ChatOpenAI(model="gpt-4o-mini")

# chunks 
splitter = RecursiveCharacterTextSplitter(chunk_size=300,chunk_overlap=50)
chunks = splitter.split_documents(docs)

# embeddings
embeddings = OpenAIEmbeddings()

# storing in DB
vectorstore = FAISS.from_documents(chunks,embeddings)

#retrival
retriver = vectorstore.as_retriever(search_kwargs={"k": 2})



prompt = ChatPromptTemplate.from_template(
    """
    You are a helpful person document answer asssitent 
    so give me answer into documents
    
    context:
    {context}
    
    Question:
    {Question}
    
    
    """   
)

chains = ({'context':retriver,'Question':RunnablePassthrough()} | prompt | model | StrOutputParser())

while True:
    
    user_input = input("Enter You Question : ")
    
    if user_input.strip().lower() in ['exit','by','close']:
        print("ByBy")
        break
    
    result = chains.invoke(user_input)
    
    print(result)