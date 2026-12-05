from bs4 import BeautifulSoup
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langgraph.graph import END, START, StateGraph
from pydantic import BaseModel
from typing_extensions import TypedDict
import requests

load_dotenv()


class QuoteItem(TypedDict):
    quote: str
    author: str
    meaning: str
    birth_date: str


class State(TypedDict):
    quotes: list[QuoteItem]


class EnrichedItem(BaseModel):
    meaning: str
    birth_date: str


def scrape_step(state: State) -> dict:
    r = requests.get("https://quotes.toscrape.com/", timeout=10)
    r.raise_for_status()
    soup = BeautifulSoup(r.text, "html.parser")

    items: list[QuoteItem] = []
    for card in soup.select("div.quote"):
        quote_el = card.select_one("span.text")
        author_el = card.select_one("small.author")
        if quote_el and author_el:
            items.append({
                "quote": quote_el.get_text(strip=True),
                "author": author_el.get_text(strip=True),
                "meaning": "",
                "birth_date": "",
            })
    return {"quotes": items}


def enrich_step(state: State) -> dict:
    llm = ChatGroq(model="openai/gpt-oss-20b", temperature=0)
    structured_llm = llm.with_structured_output(EnrichedItem)

    updated: list[QuoteItem] = []
    for item in state["quotes"]:
        res = structured_llm.invoke(
            f"Quote: {item['quote']}\nAuthor: {item['author']}\n"
            "Give a short meaning of the quote and the author's birth date (or 'Unknown')."
        )
        updated.append({
            "quote": item["quote"],
            "author": item["author"],
            "meaning": res.meaning,
            "birth_date": res.birth_date,
        })
    return {"quotes": updated}


graph = StateGraph(State)
graph.add_node("scrape", scrape_step)
graph.add_node("enrich", enrich_step)
graph.add_edge(START, "scrape")
graph.add_edge("scrape", "enrich")
graph.add_edge("enrich", END)
workflow = graph.compile()

result = workflow.invoke({"quotes": []})
for row in result["quotes"][:3]:
    print(row)