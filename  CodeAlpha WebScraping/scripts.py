import os
import time
import requests
from bs4 import BeautifulSoup
import pandas as pd

BASE_URL = "https://books.toscrape.com/catalogue/page-{}.html"
RATING_MAP = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}

def scrape_books(num_pages=50):
    books = []

    for page in range(1, num_pages + 1):
        url = BASE_URL.format(page)
        response = requests.get(url, timeout=10)
        response.encoding = "utf-8"

        if response.status_code != 200:
            print(f"Stopped at page {page} (status code: {response.status_code})")
            break

        soup = BeautifulSoup(response.text, "html.parser")
        articles = soup.find_all("article", class_="product_pod")

        for article in articles:
            title = article.h3.a["title"]
            price_text = article.find("p", class_="price_color").text.strip()
            price = float(price_text.replace("£", ""))
            rating_class = article.find("p", class_="star-rating")["class"][1]
            rating = RATING_MAP.get(rating_class, 0)
            availability = article.find("p", class_="instock availability").text.strip()
            relative_link = article.h3.a["href"]
            product_url = f"https://books.toscrape.com/catalogue/{relative_link}"

            books.append({
                "Title": title,
                "Price_GBP": price,
                "Rating": rating,
                "Availability": availability,
                "Product_URL": product_url
            })

        print(f"Scraped page {page}/{num_pages} ({len(books)} books collected)")
        time.sleep(0.2)

    return pd.DataFrame(books)

if __name__ == "__main__":
    os.makedirs("data", exist_ok=True)
    df = scrape_books(num_pages=50)
    output_path = "data/books_scraped.csv"
    df.to_csv(output_path, index=False)
    print(f"\nDone! Saved {len(df)} records to {output_path}")