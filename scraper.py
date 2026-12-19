
import json
import time
from collections import Counter
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup


BASE_URL = "https://quotes.toscrape.com/"
HEADERS = {
    "User-Agent": "InternCircle-Student-Learning-Project/1.0"
}


def scrape_quotes():
    """Fetch quotes from all available pages."""
    url = BASE_URL
    all_quotes = []

    while url:
        try:
            response = requests.get(
                url,
                headers=HEADERS,
                timeout=10
            )

            response.raise_for_status()

        except requests.exceptions.RequestException as error:
            print("Website request failed:", error)
            break

        soup = BeautifulSoup(response.text, "html.parser")
        quote_boxes = soup.select("div.quote")

        if not quote_boxes:
            print("No quotes found on this page.")
            break

        for box in quote_boxes:
            quote_text = box.select_one("span.text")
            author_name = box.select_one("small.author")

            if quote_text is None or author_name is None:
                continue

            tags = [
                tag.get_text(strip=True)
                for tag in box.select("a.tag")
            ]

            quote_data = {
                "text": quote_text.get_text(strip=True),
                "author": author_name.get_text(strip=True),
                "tags": tags
            }

            all_quotes.append(quote_data)

        print("Scraped", len(all_quotes), "quotes so far.")

        next_page = soup.select_one("li.next a")

        if next_page:
            url = urljoin(url, next_page.get("href"))
            time.sleep(1)
        else:
            url = None

    return all_quotes


def save_json(quotes):
    """Save quotes in JSON format."""
    with open("quotes.json", "w", encoding="utf-8") as file:
        json.dump(
            quotes,
            file,
            indent=2,
            ensure_ascii=False
        )

    print("Quotes saved to quotes.json")


def save_text(quotes):
    """Save quotes in readable text format."""
    with open("quotes.txt", "w", encoding="utf-8") as file:
        for number, quote in enumerate(quotes, start=1):
            file.write(f"Quote {number}\n")
            file.write(f"Text: {quote['text']}\n")
            file.write(f"Author: {quote['author']}\n")
            file.write(f"Tags: {', '.join(quote['tags'])}\n")
            file.write("-" * 60 + "\n")

    print("Quotes saved to quotes.txt")


def show_summary(quotes):
    """Display a summary of scraped quotes."""
    print("\n===== SCRAPING SUMMARY =====")

    if not quotes:
        print("No quotes were collected.")
        return

    authors = Counter(
        quote["author"] for quote in quotes
    )

    all_tags = []

    for quote in quotes:
        all_tags.extend(quote["tags"])

    tags = Counter(all_tags)

    print("Total Quotes:", len(quotes))

    if authors:
        author, count = authors.most_common(1)[0]
        print("Most Quoted Author:", author)
        print("Number of Quotes:", count)

    if tags:
        tag, count = tags.most_common(1)[0]
        print("Most Common Tag:", tag)
        print("Tag Count:", count)
    else:
        print("No tags found.")


def main():
    print("=" * 45)
    print("       WEB SCRAPER FOR QUOTES")
    print("=" * 45)

    print("\nConnecting to website...")
    quotes = scrape_quotes()

    if not quotes:
        print("\nNo data collected. Please check your internet connection.")
        return

    save_json(quotes)
    save_text(quotes)
    show_summary(quotes)

    print("\nScraping completed successfully!")


if __name__ == "__main__":
    main()
