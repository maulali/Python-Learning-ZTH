from bs4 import BeautifulSoup
import requests


url = "https://books.toscrape.com/"
r = requests.get(url)


print(r.text)
print("*"*100)

soup = BeautifulSoup(r.text,'html.parser')

print(soup.title.string)
print("*"*100)

# print(soup.select("div.product_price"))

for book in soup.find_all("article", class_="product_pod"):
    title = book.h3.a["title"]
    price = book.find("p", class_="price_color").get_text(strip=True)
    stock = book.select_one('p.instock_availability i.icon-ok') is not None
    print(f"title :{title} -> price : {price} -> stock : {stock}")
    print("*"*100)



