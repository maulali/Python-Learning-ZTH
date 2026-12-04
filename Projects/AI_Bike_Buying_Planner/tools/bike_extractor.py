import json
from pathlib import Path
from bs4 import BeautifulSoup


# Project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# File paths
HTML_FILE = BASE_DIR / "data" / "sample_bikes.html"
JSON_FILE = BASE_DIR / "data" / "bikes.json"


def extract_bikes():

    with open(HTML_FILE, "r", encoding="utf-8") as file:
        html = file.read()

    soup = BeautifulSoup(html, "html.parser")

    bikes = []

    bike_cards = soup.find_all("div", class_="bike-card")

    for card in bike_cards:

        name = card.find("h2")
        price = card.find("span", class_="price")
        brand = card.find("span", class_="brand")

        if name and price and brand:

            bike = {
                "name": name.get_text(strip=True),
                "price": price.get_text(strip=True),
                "brand": brand.get_text(strip=True),
                "source": "Sample HTML"
            }

            bikes.append(bike)

    return bikes


def save_bikes(bikes):

    JSON_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(JSON_FILE, "w", encoding="utf-8") as file:

        json.dump(
            bikes,
            file,
            indent=4,
            ensure_ascii=False
        )

    print(f"\n{len(bikes)} bikes saved successfully!")


if __name__ == "__main__":

    bike_data = extract_bikes()

    print("\nExtracted Bike Information:")

    for bike in bike_data:
        print(bike)

    save_bikes(bike_data)