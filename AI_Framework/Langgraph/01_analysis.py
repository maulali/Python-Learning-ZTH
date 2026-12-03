from langgraph.graph import StateGraph,START,END
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from typing import TypedDict


load_dotenv()

model = ChatGroq(model="openai/gpt-oss-20b")

class State(TypedDict):
    
    input:str
    summary:str
    topic:str
    analysis:str
    
    
def get_summary(state:State):
    
    input = state['input']


    prompt = f"""You are a helpfull assistent so give me summary given context : {input} """
    
    result = model.invoke(prompt).content
    
    return  {'summary':result} 


def get_topic(state:State):
    summary = state['summary']
    
    prompt = f"""You are a summry specialist so analyze given summary {summary} and give me what topic in this summary and give me only topic"""
    
    response = model.invoke(prompt).content


    return {'topic':response}


def get_analysis(state:State):
    
    topic = state['topic']
    
    prompt = f"""You are a helpful analyzer so analyze {topic} this given topic is positive tone or negative tone and give me only in Positive or Negative"""


    response = model.invoke(prompt).content
    
    return {'analysis':response}


graph = StateGraph(State)

graph.add_node("get_summary",get_summary)
graph.add_node("get_topic",get_topic)
graph.add_node("get_analysis",get_analysis)

graph.add_edge(START,"get_summary")
graph.add_edge("get_summary","get_topic")
graph.add_edge("get_topic","get_analysis")
graph.add_edge("get_analysis",END)

workflow = graph.compile()

response = workflow.invoke({'input':"You are Bad"})

print(response['summary'])
print("="*100)
print(response['topic'])
print("="*100)
print(response['analysis'])




