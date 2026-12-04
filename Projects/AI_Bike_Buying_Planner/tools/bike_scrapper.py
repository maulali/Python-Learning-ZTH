import requests
from pathlib import Path
from urllib.robotparser import RobotFileParser


# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
HTML_FILE = BASE_DIR / "data" / "bikewale_page.html"

# BikeWale new-bike listing page
URL = "https://www.bikewale.com/new-bikes-in-india/"

HEADERS = {
    "User-Agent": "AI-Bike-Buying-Planner-Learning-Project"
}


def check_robots_permission(url):

    robots_url = "https://www.bikewale.com/robots.txt"

    parser = RobotFileParser()
    parser.set_url(robots_url)
    parser.read()

    return parser.can_fetch(HEADERS["User-Agent"], url)


def fetch_page(url):

    if not check_robots_permission(url):
        print("Robots.txt does not allow this page.")
        return None

    response = requests.get(
        url,
        headers=HEADERS,
        timeout=20
    )

    response.raise_for_status()

    return response.text


def save_html(html):

    HTML_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(HTML_FILE, "w", encoding="utf-8") as file:
        file.write(html)

    print("HTML saved:", HTML_FILE)


if __name__ == "__main__":

    html = fetch_page(URL)

    if html:
        save_html(html)
        print("Page fetched successfully.")