import base64
from io import BytesIO
import os
from openai import OpenAI
from PIL import Image
from dotenv import load_dotenv

load_dotenv()

# Environment variable mein apni API key set karein:
# PowerShell: $env:OPENAI_API_KEY="sk-your_api_key"
client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])


def image_to_data_url(image_path: str) -> str:
    with Image.open(image_path) as img:
        img = img.convert("RGB")
        buffer = BytesIO()
        img.save(buffer, format="png")
        b64_data = base64.b64encode(buffer.getvalue()).decode("utf-8")
    return f"data:image/jpeg;base64,{b64_data}"


image_data_url = image_to_data_url("AI_Framework\RAG\screenshot.png")

response = client.responses.create(
    model="gpt-5",
    input=[
        {
            "role": "user",
            "content": [
                {
                    "type": "input_text",
                    "text": "Is image mein kya dikh raha hai? Key points mein short summary do.",
                },
                {
                    "type": "input_image",
                    "image_url": image_data_url,
                },
            ],
        }
    ],
)

print(response.output_text)