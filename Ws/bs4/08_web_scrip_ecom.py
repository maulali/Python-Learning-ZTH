from bs4 import BeautifulSoup
import pandas as pd
import requests

url = "https://www.scrapingcourse.com/ecommerce/"
r = requests.get(url)

soup = BeautifulSoup(r.text,'html.parser')

print(soup.title.string)
print("*"*100)

data = {"Product":[],"Price":[]}
for product in soup.select("li.product"):
    product_name = product.select_one("h2.product-name.woocommerce-loop-product__title").get_text(strip=True)
    price = product.select_one("span.price").get_text(strip=True)
    data['Product'].append(product_name)
    data['Price'].append(price)

# for pro,pri in zip(data['Product'],data['Price']):
#     print(f"{pro} | {pri}")
    
import os

paths = os.path.basename(__file__)
paths2 = os.path.dirname(__file__)
paths3 = os.path.curdir
paths4 = os.path.exists(paths)


folder_path = os.path.dirname(__file__)
file_name = "Product_price.csv"
file_path = os.path.join(folder_path,file_name)

df = pd.DataFrame.from_dict(data)
df.to_csv(file_path,index=False)

    


