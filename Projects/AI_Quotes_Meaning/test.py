
# from typing import Annotated
# from typing_extensions import TypedDict

# from langchain_groq import ChatGroq
# from langchain_core.messages import AnyMessage
# from langgraph.graph import StateGraph, START, END
# from langgraph.graph.message import add_messages
# from langgraph.checkpoint.memory import InMemorySaver

# from dotenv import load_dotenv

# load_dotenv()

# # 1. Initialize LLM
# llm = ChatGroq(
#     model="openai/gpt-oss-20b"
# )

# # 2. Create State
# class State(TypedDict):
#     messages: Annotated[list[AnyMessage], add_messages]


# # 3. Create Agent
# def agent(state: State):
#     response = llm.invoke(state["messages"])

#     return {"messages": [response]}


# # 4. Create Graph
# builder = StateGraph(State)

# builder.add_node("agent", agent)

# builder.add_edge(START, "agent")
# builder.add_edge("agent", END)


# # 5. Add InMemorySaver
# memory = InMemorySaver()

# app = builder.compile(checkpointer=memory)


# # 6. Run Agent
# config = {"configurable": {"thread_id": "user-1"}}

# while True:

#     user_input = input("\nYou: ")

#     if user_input.lower() == "exit":
#         break

#     response = app.invoke({"messages": [{"role": "user", "content": user_input}]},config=config)

#     print("\nAI:", response["messages"][-1].content)



# from langchain_groq import ChatGroq
# from langgraph.graph import StateGraph,START,END
# from dotenv import load_dotenv
# from typing import TypedDict,Annotated
# from langgraph.graph.message import add_messages
# from langchain_core.messages import BaseMessage

# load_dotenv()

# model = ChatGroq(model='openai/gpt-oss-20b')

# class State(TypedDict):
#     messages:Annotated[list[BaseMessage],add_messages]
    
# def chat(state:State):
    
#     messages = state['messages']
    
#     result = model.invoke(messages)
    
#     return {'messages':result.content}

# graph = StateGraph(State)

# graph.add_node("Chat",chat)

# graph.add_edge(START,"Chat")
# graph.add_edge('Chat',END)

# flow = graph.compile()



# result = flow.invoke({'messages':"What is AI"})

# print(result['messages'])



from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

# .env file se OPENAI_API_KEY load karein
# load_dotenv()

# Model initialize karein
model = ChatOpenAI(model="gpt-4o-mini")

# Question poochein aur response print karein
response = model.invoke("What is AI in 2 simple lines?")
print(response.content)