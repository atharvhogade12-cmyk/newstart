import requests
from bs4 import BeautifulSoup

print("--- FETCHING DAILY QUOTES ---")


url = "http://quotes.toscrape.com"
response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")


all_quotes = soup.find_all("span", class_="text")
all_authors = soup.find_all("small", class_="author")


for i in range(len(all_quotes)):
    print(f"Quote: {all_quotes[i].text}")
    print(f"By: {all_authors[i].text}")
    print("-" * 20)