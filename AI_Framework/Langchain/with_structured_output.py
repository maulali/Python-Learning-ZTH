from langchain_groq import ChatGroq
from dotenv import load_dotenv
from typing import TypedDict,Annotated

load_dotenv()

model = ChatGroq(model="openai/gpt-oss-20b")

class Review(TypedDict):
    # summary:str
    summary:Annotated[str,"A brief summary of the review"]
    # sentiment:str
    sentiment:Annotated[str,"Return a sentiment of the review either negative, positive or netral"]
    
structure_model = model.with_structured_output(Review)

response = structure_model.invoke("""The hardware is great, but the software feels bloated.
    There are too many pre-installed apps that I can’t remove.
    Also, the UI looks outdated compared to other brands.
    Hoping for a software update to fix this.""")

print(response)
print(response['summary'])
print(response['sentiment'])
    
    