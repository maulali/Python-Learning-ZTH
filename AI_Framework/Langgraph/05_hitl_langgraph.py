from langgraph.graph import StateGraph,START,END
from langgraph.checkpoint.memory import InMemorySaver
from langchain_groq import ChatGroq
from langgraph.types import Command,interrupt
from typing import TypedDict,Literal,Annotated
from pydantic import BaseModel,Field
from langgraph.types import interrupt,Command
from langgraph.graph.message import add_messages
from langchain_core.messages import AnyMessage,AIMessage
from langchain_core.messages import AnyMessage,BaseMessage

from model import llm

model = llm()

class ChatState(TypedDict):
    messages:Annotated[list[BaseMessage],add_messages]
    

def chat(state:ChatState):
    
    decision = interrupt({
        'type':'approval',
        'reason':'Model is about to answer a user question.',
        'question':state['messages'][-1].content,
        "instruction":"Approve this question Answer Yes/No"
    })
    
    if decision['approved'] == 'No':
        return  {'messages':[AIMessage(content="Not approved.")]}
    else:
        response = model.invoke(state['messages'])
        return {'messages':[response]}
    
    
graph = StateGraph(ChatState)

graph.add_node("chat",chat)

graph.add_edge(START,'chat')
graph.add_edge('chat',END)


checkpointer = InMemorySaver()
app = graph.compile(checkpointer=checkpointer)

config = {'configurable':{'thread_id':"1234"}}

initial_input = {
    "messages":[
        ('user',"explain gradiant decent in very simple terms.")
    ]
}

res = app.invoke(initial_input,config=config)

print(res)

input_user = input("Approve this question Answer Yes/No: ")

res2 = app.invoke(Command(resume={'approved':input_user}),config=config)

print(res2['messages'])