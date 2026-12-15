from bs4 import BeautifulSoup
import requests


with open("Ws\sample.html",'r') as f:
    html_doc = f.read()
    
soup = BeautifulSoup(html_doc,'html.parser')
# print(soup.prettify())
# print(soup.title.string)
# print(soup.div)
# print(soup.find_all("div"))


for link in soup.find_all("a"):
    # print(link)
    # print(link.get("href"))
    print(link.text)
    
s = soup.find(id='link3')

# print(s)
# print(s.get('href'))


# italic css selector

print(soup.select("div.italic"))
# print(soup.span.get('class'))


print(soup.find(id="italic"))


soup = BeautifulSoup(r,'htm')

 