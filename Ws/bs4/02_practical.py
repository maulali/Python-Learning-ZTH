from bs4 import BeautifulSoup
import requests


with open("Ws\sample2.html",'r') as f:
    
    html_doc = f.read()
    
    
soup = BeautifulSoup(html_doc,'html.parser')


# print(soup.prettify())

# print(soup.title)
# print(soup.title.string)

# print(soup.text)

# print(soup.prettify())
# print(soup.find_all("th"))
print("*"*100)

# print(soup.div)

# for i in soup.find_all("th"):
    # print(i.text)
    

# print(soup.find(id="main-header"))
# print("*"*100)

# print(soup.select("div.product-list"))

for child in soup.find(class_='container').children:
    print(child)