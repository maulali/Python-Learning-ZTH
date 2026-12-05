from langgraph.graph import StateGraph,START,END
from langgraph.checkpoint.memory import InMemorySaver
from langchain_groq import ChatGroq
from langgraph.types import Command,interrupt
from typing import TypedDict,Literal
from pydantic import BaseModel,Field
from langgraph.types import interrupt,Command

from model import llm

model = llm()

class MailState(BaseModel):
    
    query:str=""
    draft:str=""
    human_feedback:str=""
    final_response:str=""
    
def DraftMail(state:MailState)->MailState:
    
    if state.human_feedback:
        draft = model.invoke(f"""
                             Rewrite this draft email for {state.query}
                             You have generated this mail : {state.draft},
                             Human feedack to apply : {state.human_feedback},
                             
                             
                             """)
    else:
      
        draft = model.invoke(state.query).content
    state.draft=draft
    return state

def HumanFeedBack(state:MailState) -> MailState:
    
    feedback=interrupt({
        "draft_email":state.draft,
        "question":"Do you want to continue or re-write the mail"
    })
    
    fb = (feedback or "").strip().lower()
    
    if fb in ("approved","ok","yes"):
        state.human_feedback = ""
        return state
    else:
        state.human_feedback = feedback
        return state  
    
def finalize_node(state:MailState) -> MailState:
    
    if state.human_feedback:
        state.final_response = state.human_feedback
        return state
    else:
        print("Email sent successfully...")
        state.final_response = "Email sent succefully"
        return state
    
    
def condinal_routing(state:MailState) ->Literal['DraftEmail',"finalize_node"]:
    
    if state.human_feedback:
        return 'DraftEmail'
    else:
        return 'finalize_node'
    
    
graph = StateGraph(MailState)

graph.add_node("DraftEmail",DraftMail)
graph.add_node("HumanFeedBack",HumanFeedBack)
graph.add_node("finalize_node",finalize_node)

graph.add_edge(START,"DraftEmail")
graph.add_edge("DraftEmail","HumanFeedBack")
graph.add_conditional_edges("HumanFeedBack",condinal_routing)
graph.add_edge("finalize_node",END)


checkpointer = InMemorySaver()
workflow = graph.compile(checkpointer=checkpointer)

# from IPython.display import Image

# Image(workflow.get_graph(),draw_mermaid_pnd())


config = {'configurable':{'thread_id':"1"}}
res = workflow.invoke({'query':"i want to send a email for Medical Leave request,dates will be 2nd june to 5th june so create a simple mail"},config=config)
res = workflow.invoke(Command(resume="i dont want sent mail"),config=config)
print(res['final_response'])
print(res['draft'])