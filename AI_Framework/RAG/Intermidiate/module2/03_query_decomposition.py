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

prompt = ChatPromptTemplate.from_template(
    """
    Break the user question into 3 or 4
    simple independent questions.

    Return one question per line.

    User Question:
    {question}
    """
)

chain = prompt | llm | StrOutputParser()

question = input("Enter complex question: ")

sub_questions = chain.invoke({
    "question": question
})

vector_db = FAISS.from_documents(docs,embeddings)

print("Sub Questions:",sub_questions)

all_results = []

for q in sub_questions.splitlines():

    if not q.strip():
        continue

    results = vector_db.similarity_search(q,k=2)
    
    for docs in results:
        print(docs.page_content)

    all_results.extend(results)

print("Total Retrieved Documents:", len(all_results))