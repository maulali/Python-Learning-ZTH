from pathlib import Path
from bs4 import BeautifulSoup


# Project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# HTML file path
HTML_FILE = BASE_DIR / "data" / "bikewale_page.html"


def inspect_html():

    if not HTML_FILE.exists():
        print("HTML file not found!")
        return

    with open(HTML_FILE, "r", encoding="utf-8") as file:
        html = file.read()

    soup = BeautifulSoup(html, "html.parser")

    # Display page title
    if soup.title:
        print("Page Title:", soup.title.text.strip())

    # Display headings
    print("\nPage Headings:")

    for heading in soup.find_all(["h1", "h2", "h3"]):
        print(heading.get_text(strip=True))

    # Display links
    print("\nPage Links:")

    for link in soup.find_all("a", href=True)[:20]:
        print(
            "Text:", link.get_text(strip=True),
            "| URL:", link["href"]
        )


if __name__ == "__main__":
    inspect_html()