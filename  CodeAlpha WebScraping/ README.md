# CodeAlpha — Task 1: Web Scraping (Books to Scrape)

## 1. Project Overview

This project is **Task 1 (Web Scraping)** of the **CodeAlpha Data Analytics Internship**. It automates the extraction of a structured dataset of **1,000 books** across **50 paginated web pages** from the public web scraping sandbox [Books to Scrape](https://books.toscrape.com/).

 
## 2. Objectives & Key Features

* **Automated Pagination:** Dynamically iterates through all 50 catalog pages (`page-1.html` to `page-50.html`) with HTTP status-code validation.

* **HTML Parsing:** Extracts structured product fields from `<article class="product_pod">` elements using `BeautifulSoup4`.

* **Inline Data Cleaning:**

  * Forces `UTF-8` encoding to prevent currency symbol corruption (`Â£` → `£`).

  * Strips currency symbols and converts prices into numeric `float` values (`Price_GBP`).

  * Maps text-based star rating classes (`One`–`Five`) into integer values (`1`–`5`).

  * Resolves relative product paths into complete, clickable URLs.

* **Polite Scraping:** Includes a `0.2`-second delay (`time.sleep(0.2)`) and request timeouts (`timeout=10`) to avoid overwhelming the server.

* **Structured Export:** Automatically creates the `data/` directory if missing and saves the dataset cleanly via `pandas`.

## 3. Project Structure

```
CodeAlpha_WebScraping/
├── README.md                 # Project documentation
├── requirements.txt          # Python dependencies
├── scripts.py                # Main web scraping script
└── data/
    └── books_scraped.csv     # Extracted dataset (1,000 rows × 5 columns)

```

## 4. Tech Stack

| Tool / Library | Purpose | 
| ----- | ----- | 
| **Python 3** | Core programming language | 
| **Requests (`>=2.31.0`)** | Sending HTTP GET requests and handling responses | 
| **BeautifulSoup4 (`>=4.12.0`)** | Parsing HTML documents and navigating the DOM | 
| **Pandas (`>=2.0.0`)** | Structuring extracted records into a DataFrame and exporting to CSV | 

## 5. Dataset Schema (`data/books_scraped.csv`)

* **Source:** `https://books.toscrape.com/`

* **Total Records:** 1,000 books (50 pages × 20 books per page)

* **Missing Values:** 0

| Column Name | Data Type | Description | Example | 
| ----- | ----- | ----- | ----- | 
| `Title` | `string` | Full title of the book | `A Light in the Attic` | 
| `Price_GBP` | `float` | Book price in British Pounds (£) | `51.77` | 
| `Rating` | `int` | Star rating on a 1–5 scale | `3` | 
| `Availability` | `string` | Current stock status | `In stock` | 
| `Product_URL` | `string` | Direct URL to the book's product page | `https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html` | 

## 6. How to Run Locally

### Prerequisites

* Python 3.8 or higher installed on your machine.

* Internet connection to access `books.toscrape.com`.

### Step-by-Step Setup

1. **Navigate to the project directory** (or clone the repository once uploaded to GitHub):

   ```
   cd CodeAlpha_WebScraping
   
   ```

2. **Create and activate a virtual environment** *(recommended)*:

   * **macOS / Linux:**

     ```
     python3 -m venv venv
     source venv/bin/activate
     
     ```

   * **Windows:**

     ```
     python3 -m venv venv
     venv\Scripts\activate
     
     ```

3. **Install dependencies:**

   ```
   python3 -m pip install -r requirements.txt
   
   ```

4. **Run the scraper:**

   ```
   python3 scripts.py
   
   ```

5. **Verify the output:**
   The script logs progress for each page and saves the final CSV to `data/books_scraped.csv`. You can preview the first 5 rows with:

   ```
   head -n 5 data/books_scraped.csv
   
   ```

### Expected Terminal Output

```
Scraped page 1/50 (20 books collected)
Scraped page 2/50 (40 books collected)
...
Scraped page 50/50 (1000 books collected)

Done! Saved 1000 records to data/books_scraped.csv

```

## 7. Author & Internship Details

* **Intern:** Din Islam Sheikh

* **Program:** Data Analytics Internship — [CodeAlpha](https://www.codealpha.tech/)

* **LinkedIn:** https://www.linkedin.com/in/dinislamsheikh/