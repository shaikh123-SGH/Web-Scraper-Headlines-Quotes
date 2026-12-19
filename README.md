
# Web Scraper for Headlines & Quotes

## About the Project

This is a Python web scraping project that collects quotes, authors, and tags from Quotes to Scrape.

The project uses Requests to fetch website data and BeautifulSoup to extract information from HTML pages.

## Features

- Fetches quotes from a public practice website.
- Extracts quote text and author names.
- Collects tags related to each quote.
- Scrapes multiple pages automatically.
- Saves collected data in JSON format.
- Creates a readable text file.
- Displays a summary of the collected data.
- Handles request errors and missing elements.
- Uses a delay between page requests.

## Technologies Used

- Python
- Requests
- BeautifulSoup
- JSON
- Collections Counter

## Data Source

https://quotes.toscrape.com/

This website is specifically created for practising web scraping.

## Project Files

- scraper.py - Main web scraping program.
- quotes.json - Stores the collected quotes in JSON format.
- quotes.txt - Stores quotes in readable text format.
- README.md - Project documentation.

## Installation

Install the required libraries:

    python -m pip install requests beautifulsoup4

## How to Run

1. Install Python 3.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run:

    python scraper.py

## Scraping Rules

- Only the practice website is used.
- Requests have a 10-second timeout.
- A one-second delay is used between page requests.
- No login-protected or personal data is collected.
- Request errors are handled by the program.

## Output

The program saves the extracted information into quotes.json and quotes.txt.

It also displays:
- Total number of quotes.
- Most quoted author.
- Most common tag.
