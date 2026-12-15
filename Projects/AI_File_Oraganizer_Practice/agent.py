# from langchain_groq import ChatGroq
# from tools.file_search import search_folders
# from tools.folder_path import folder_path
# from dotenv import load_dotenv
# from langchain_core.prompts import ChatMessagePromptTemplate,PromptTemplate
# from langgraph.graph import START,END,StateGraph
# from typing import TypedDict,Annotated
# from langchain.messages import HumanMessage

# from langgraph.prebuilt import create_react_agent
# from langgraph.prebuilt import ToolNode,tools_condition




# load_dotenv()

# model = ChatGroq(model='openai/gpt-oss-20b')

# class State(TypedDict):
#     messages : str
    
# tools = [search_folders,folder_path]

# llm = model.bind_tools(tools)



# prompt = """
#     You are a Folder Search Assistant.

#     Your task is to search folders based on user instructions.

#     Rules:
#     1. Understand the folder name and search location.
#     2. Use search_folders tool to find folders.
#     3. Never invent folder paths.
#     4. Present search results clearly.
#     5. I

# """

# def agent_node(state:State):
    
#     data= state['messages']
    
#     result = llm.invoke(data)
    
#     return result


# tools = ToolNode(tools)

# graph = StateGraph(State)

# graph.add_node("agent",agent_node)
# graph.add_node("tools",tools)

# graph.add_edge(START,"agent")
# graph.add_conditional_edges("agent",tools_condition)

# agent_new = graph.compile()


# # agent_new = create_react_agent(model=model,tools=tools,prompt=prompt)




from typing import TypedDict, Annotated

from dotenv import load_dotenv

from langchain_openai import ChatOpenAI
from langchain_core.messages import BaseMessage
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.messages import ToolMessage

from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode, tools_condition

from tools.file_search import search_folders


load_dotenv()


# 1. LLM
llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)


# 2. Tools
tools = [search_folders]

llm_with_tools = llm.bind_tools(tools)


# 3. State
class AgentState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]


# 4. Agent Node
def agent_node(state: AgentState):

    system_message = SystemMessage(
        content="""
        You are a Folder Search Assistant.

        Your job is to search folders based on user requests.

        Rules:
        1. Understand the folder name and search path.
        2. Use the search_folders tool.
        3. Never invent folder paths.
        4. Present results clearly.
        5. If the search path is missing, ask the user.
        """
    )

    response = llm_with_tools.invoke([system_message] + state["messages"])

    return {"messages": [response]}


# 5. Tool Node
tool_node = ToolNode(tools)


# 6. Build Graph
graph_builder = StateGraph(AgentState)


graph_builder.add_node("agent", agent_node)
graph_builder.add_node("tools", tool_node)


# 7. Add Edges
graph_builder.add_edge(START, "agent")


graph_builder.add_conditional_edges(
    "agent",
    tools_condition
)


graph_builder.add_edge("tools", "agent")


# 8. Compile Graph
agent_new = graph_builder.compile()
