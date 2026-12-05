from bs4 import BeautifulSoup
import requests


url = "https://quotes.toscrape.com/"

r = requests.get(url)

soup = BeautifulSoup(r.text,'html.parser')

print(soup.title.string)
print("*"*100)

cont = soup.find(class_="container")
# cont.name="span"
# cont['class'] = "myclass"
# cont.string = "I am a string"
# print(cont)


# ulTag = soup.new_tag("ul")
# liTag = soup.new_tag("li")
# liTag.string = "Home"
# ulTag.append(liTag)

# liTag = soup.new_tag("li")
# liTag.string = "About"
# ulTag.append(liTag)

# soup.html.body.insert(0,ulTag)
# with open("modified.html","w") as f:
#     f.write(str(soup))

