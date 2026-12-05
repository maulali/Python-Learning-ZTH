from bs4 import BeautifulSoup
import requests

url = "https://www.scrapethissite.com/pages/"
r = requests.get(url)

soup = BeautifulSoup(r.text,'html.parser')
count = 0
for card in soup.select("div.page"):
    count +=1
    
    heading = card.select_one("h3.page-title a").get_text(strip=True)
    description = card.select_one("p.lead.session-desc").get_text(strip=True)
    print(f"{count}. {heading}")
    
    print("*"*100)
    print(description)
    print("*"*100)