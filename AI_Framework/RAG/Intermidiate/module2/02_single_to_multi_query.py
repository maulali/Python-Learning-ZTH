from langchain_classic.retrievers import MultiQueryRetriever
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai.embeddings import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.documents import Document
from langchain_classic.retrievers import MultiQueryRetriever


load_dotenv()

llm = ChatOpenAI(model='gpt-4o-mini')

prompt = ChatPromptTemplate.from_template(
    """
    Rewrite the user question into a clear
    search query.

    Keep the original meaning.

    Question: {question}
    
    """
    
)

docs = [

    Document(page_content = "Python is used in ML."),
    Document(page_content = "Python is used in AI."),
    Document(page_content = "Python is used in Data science."),
    Document(page_content = "Django is used in Web developement.")
]

embeddings = OpenAIEmbeddings()

db = FAISS.from_documents(docs,embeddings)

# user_input = input("Enter the question : ")

# chains = prompt | llm | StrOutputParser()

# new_query = chains.invoke({'question':user_input})

# retriever = db.similarity_search(new_query,k=3)
# print("Org query: ",user_input)
# print("New query: ",new_query)

# for docs in retriever:
#     print(docs.page_content)



base_retriever = db.as_retriever(
    search_kwargs={"k": 3}
)

multi_retriever = MultiQueryRetriever.from_llm(
    retriever=base_retriever,
    llm=llm
)

question = "What is Python?"

results = multi_retriever.invoke(question)

for doc in results:
    print(doc.page_content)
