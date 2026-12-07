# from langchain_groq import ChatGroq
# import requests
# from bs4 import BeautifulSoup
# from dotenv import load_dotenv
# from typing import TypedDict
# from pydantic import BaseModel
# from langgraph.graph import StateGraph,START,END

# load_dotenv()


# class MainState(BaseModel):
#     org_quote: str
#     mean_quote:str
#     auther:str
#     auther_birth_date:str
    
# class QuoteList(BaseModel):
#     item:list[MainState]


# def web_data(state:MainState):
#     url = "https://quotes.toscrape.com/"
#     r = requests.get(url)

#     soup = BeautifulSoup(r.text,'html.parser')

#     scraped_data = []
#     for quotes in soup.select('div.quote'):
#         quote= quotes.get_text(strip=True)
#         author = quotes.select_one("small.author")
#         print(quotes.get_text(strip=True))
#         print("*"*100)  
#         print(author.get_text(strip=True))

#         print("-"*100) 
#         # scraped_data.append({'quotes':quote,'auther':author}) 
        
#     return {
#         'Quote'
#     }
    
    

# model = ChatGroq(model="openai/gpt-oss-20b")

# prompt = f"""
#     You are a helpful data-enrichment agent. 
#     For each quote and author below:
#     1. Provide the accurate meaning/translation of the quote in Hinglish (Devanagari script).
#     2. Provide the exact birth date of the author.
    
#     Scraped_quotes:
#     {scraped_data}
# """


# structured_output = model.with_structured_output(QuoteList)
# response = structured_output.invoke(prompt)

# print(response.content)

    
    
    
import os
import requests
from typing import TypedDict
from bs4 import BeautifulSoup
from pydantic import BaseModel
from langchain_groq import ChatGroq
from langgraph.graph import StateGraph, START, END
from dotenv import load_dotenv

load_dotenv()

# 1. Define Pydantic models for structured LLM output
class EnrichedQuote(BaseModel):
    original_quote: str
    hindi_meaning: str
    author: str
    author_birth_date: str

class QuoteList(BaseModel):
    items: list[EnrichedQuote]

# 2. Define the Graph State (shared memory passed between nodes)
class AgentState(TypedDict):
    url: str
    limit: int
    raw_quotes: list[dict]
    final_result: QuoteList

# 3. Node 1: Scrape the website
def scraper_node(state: AgentState):
    print("Node 1: Scraping website...")
    response = requests.get(state["url"])
    response.raise_for_status()
    
    soup = BeautifulSoup(response.text, "html.parser")
    scraped = []
    
    for quote_block in soup.find_all("div", class_="quote")[:state["limit"]]:
        text = quote_block.find("span", class_="text").get_text(strip=True)
        author = quote_block.find("small", class_="author").get_text(strip=True)
        scraped.append({"quote": text, "author": author})
        
    # Update 'raw_quotes' in the shared state
    return {"raw_quotes": scraped}

# 4. Node 2: Enrich data with Groq LLM
def llm_node(state: AgentState):
    print("Node 2: Processing with Groq LLM...")
    llm = ChatGroq(model="openai/gpt-oss-20b")
    
    # Automatically binds your Pydantic schema to Groq's JSON mode
    structured_llm = llm.with_structured_output(QuoteList)
    
    prompt = f"""
    You are a helpful data-enrichment agent.
    For each quote and author below:
    1. Provide the accurate meaning/translation of the quote in Hindi (Devanagari script).
    2. Provide the exact birth date of the author.
    
    Scraped Data:
    {state["raw_quotes"]}
    """
    
    result = structured_llm.invoke(prompt)
    
    # Update 'final_result' in the shared state
    return {"final_result": result}

# 5. Build and Compile the LangGraph Workflow
builder = StateGraph(AgentState)

builder.add_node("scraper", scraper_node)
builder.add_node("enricher", llm_node)

builder.add_edge(START, "scraper")
builder.add_edge("scraper", "enricher")
builder.add_edge("enricher", END)

agent = builder.compile()

# 6. Run the LangGraph Agent
initial_state = {
    "url": "https://quotes.toscrape.com/",
    'limit':3
}

output_state = agent.invoke(initial_state)

print("\n--- Final LangGraph Output ---")
for item in output_state["final_result"].items:
    print(f"Author: {item.author} (Born: {item.author_birth_date})")
    print(f"Quote: {item.original_quote}")
    print(f"Hindi Meaning: {item.hindi_meaning}\n")
