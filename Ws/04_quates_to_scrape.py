from bs4 import BeautifulSoup
import requests


url = "https://quotes.toscrape.com/"

r = requests.get(url)

soup = BeautifulSoup(r.text,'html.parser')

print(soup.title.string)
print("*"*100)

# extract only quotes and authers names


for card in soup.select("div.quote"):
    quote = card.select_one("span.text").get_text(strip=True)
    auther = card.select_one("small.author").get_text(strip=True)
    
    print(f"Quote : {quote} and \nAuthor : {auther}")
    print("*"*100)
    
