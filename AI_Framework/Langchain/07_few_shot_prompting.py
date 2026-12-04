from langchain_core.prompts import FewShotPromptTemplate,ChatPromptTemplate,PromptTemplate
from langchain_groq import ChatGroq
from dotenv import load_dotenv


load_dotenv()
model = ChatGroq(model="openai/gpt-oss-20b")

examples = [
    {
        'review':'bike milege is excellance',
        'sentiment':'positive'
    },
    {
        'review':'service quality is very poor',
        'sentiment':'negative'
    }    
    ]

example_prompt = PromptTemplate.from_template(
        "Review: {review}\nSentiment: {sentiment}"
)

prompt = FewShotPromptTemplate(
    examples=examples,
    example_prompt = example_prompt,
    prefix="Classify customer reviews.",
    suffix="Review: {input}\nSentiment:",
    input_variables=["input"]
)

print(prompt.format(input="The bike performance is amazing"))
