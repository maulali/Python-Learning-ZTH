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


prompt = ChatPromptTemplate.from_template(
    """
    Write a short hypothetical document
    that answers the following question.

    Question:
    {question}
    
    """
    
)

hype_chain = prompt | llm | StrOutputParser()

questions = input("Enter Question : ")

hypothetical_doc = hype_chain.invoke({'question':questions})

print("Hypothetical Document:")
print(hypothetical_doc)

results = db.similarity_search(hypothetical_doc,k=3)


print("\nRetrieved Documents:")

for doc in results:
    print(doc.page_content)