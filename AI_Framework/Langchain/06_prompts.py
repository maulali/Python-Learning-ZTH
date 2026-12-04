from langchain_groq import ChatGroq
from langchain.messages import AIMessage,HumanMessage,SystemMessage
from langchain_core.prompts import ChatPromptTemplate,PromptTemplate
from dotenv import load_dotenv

load_dotenv()
model = ChatGroq(model="openai/gpt-oss-20b")

prompts = PromptTemplate.from_template("Explain {topic} in simple words with an example.")
final_prompt = prompts.format(topic ="Artificial Intelligence")

# print(final_prompt)

# example with LLM

chains = prompts | model

#without streamin
result = chains.invoke(final_prompt)

# with streaming
# for data in chains.stream(final_prompt):
#     print(data.content,end="",flush=True)
    
    
    
# chatprompt template

prompt = ChatPromptTemplate.from_messages([
    ("system","You are a professional Python teacher."),
    ("human","Tell me {topic} in detail")
])

chains = prompt | model

result = chains.invoke({'topic':"AI"})

print(result.content)
    