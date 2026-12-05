from bs4 import BeautifulSoup
import requests

url = "https://www.scrapethissite.com/pages/"
r = requests.get(url)

soup = BeautifulSoup(r.text,'html.parser')

cont = soup.find(class_="container")
print(cont.has_attr("contenteditable"))


def has_class_but_not_id(tag):
    return tag.has_attr("class") and not tag.has_attr('id')
def has_class_but_not_id(tag):
    return tag.has_attr("class") and not tag.has_attr('id')

def has_content(tags):
    return tags.has_attr("content")

results2 = soup.find_all(has_content)
print(results2)

results = soup.find_all(has_class_but_not_id)
print(results)

