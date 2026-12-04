from langchain_groq import ChatGroq
from pydantic import BaseModel,Field
from dotenv import load_dotenv

load_dotenv()
model = ChatGroq(model="openai/gpt-oss-20b")



class Movie(BaseModel):
    
    """A movie with details."""
    title: str = Field(description="The title of the movie")
    year: int = Field(description="The year the movie was released")
    director: str = Field(description="The director of the movie")
    rating: float = Field(description="The movie's rating out of 10")


    
sturcuted_output = model.with_structured_output(Movie)

result = sturcuted_output.invoke("Provide details about the movie Matrix")


print(result)
    