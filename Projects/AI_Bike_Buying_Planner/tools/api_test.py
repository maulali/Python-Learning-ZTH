
import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("APICODEX_API_KEY")

url = "https://api.apicodex.io/countries/v1/all"

headers = {
    "X-Api-Key": API_KEY
}

response = requests.get(
    url,
    headers=headers,
    timeout=20
)

print("Status Code:", response.status_code)

if response.status_code == 200:
    data = response.json()
    print("API Connected Successfully!")
    print(data)
else:
    print("API Error:", response.text)
