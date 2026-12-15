from langchain_community.document_loaders import TextLoader
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser


load_dotenv()

model = ChatGroq(model='openai/gpt-oss-20b')
file = r"D:\Python-Learning-ZTH\AI_Framework\RAG\ADVANCE_RAG\notes.txt"
loader = TextLoader(file,
                    encoding='utf-8')

prompt = PromptTemplate(
    template="Write a summary for the following poem - \n {poem}",
    input_variables=['poem']
    
)

parser = StrOutputParser()

chain = prompt | model | parser



docs = loader.load()

print(type(docs))

print(len(docs))

print(docs[0].page_content)
print(docs[0].metadata)

