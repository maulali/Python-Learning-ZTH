from langchain_core.prompts import ChatPromptTemplate
from langchain_openai.embeddings import OpenAIEmbeddings
from langchain_openai import ChatOpenAI
from langchain_community.vectorstores import FAISS
from dotenv import load_dotenv
from langchain_core.documents import Document
from langchain_core.output_parsers import StrOutputParser


load_dotenv()

model = ChatOpenAI(model='gpt-4o-mini',temperature=0)

docs = [

    Document(page_content = "Python is used in ML."),
    Document(page_content = "Python is used in AI."),
    Document(page_content = "Python is used in Data science."),
    Document(page_content = "Django is used in Web developement.")
]

embeddings = OpenAIEmbeddings()

db = FAISS.from_documents(docs,embeddings)

prompt = ChatPromptTemplate.from_template(
    """
    Rewrite the user question into a clear search query.
    Keep the original meaning.

    Question: {question}
    
    """
    
)

user_input = input("Enter Question : ")
print("User query : ",user_input)

chains = prompt | model | StrOutputParser()

new_query = chains.invoke({'question' : user_input})
print("User query : ",new_query)

retriever = db.similarity_search(
    new_query,
    k=3
)

for doc in retriever:
    print(doc.page_content)