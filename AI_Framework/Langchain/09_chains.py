from langchain_core.prompts import FewShotPromptTemplate,ChatPromptTemplate,PromptTemplate
from langchain_groq import ChatGroq
from dotenv import load_dotenv


load_dotenv()
model = ChatGroq(model="openai/gpt-oss-20b")

desing = "*"*100

q1 = ChatPromptTemplate.from_messages([
    ('system','You are a helpful assistent'),
    ('user',"What is {topic1}")
])
q2 = ChatPromptTemplate.from_messages([
    ('system','You are a helpful assistent'),
    ('user',"What is {topic2}")
]) 
q3 = ChatPromptTemplate.from_messages([
    ('system','You are a helpful assistent'),
    ('user',"What is {topic3}")
]) 

chains =  q1 | model

questions = [q1,q2,q3]

input = {"topic1":'AI',"topic2":'ML',"topic3":'DL'}

result = chains.invoke({"topic1":'AI',"topic2":'ML',"topic3":'DL'})

for q in questions:
    for i in input.items():
        q.invoke()

print(result.content)

