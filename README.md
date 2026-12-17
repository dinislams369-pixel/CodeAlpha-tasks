 # CodeAlpha — Data Analytics Internship Portfolio

This repository contains all **4 completed tasks** for the **CodeAlpha Data Analytics Virtual Internship**. The projects demonstrate an end-to-end data analytics workflow—from automated web scraping and exploratory statistical analysis to interactive visualization dashboards and live NLP sentiment analysis.

## 1. Projects Overview

| Task | Folder | Focus Area | Key Highlights | 
| ----- | ----- | ----- | ----- | 
| **Task 1: Web Scraping** | [`CodeAlpha WebScraping/`](./CodeAlpha%20WebScraping) | Data Collection | Scraped **1,000 books** across 50 pages from *Books to Scrape* with UTF-8 cleaning and CSV export (`books_scraped.csv`). | 
| **Task 2: Exploratory Data Analysis (EDA)** | [`CodeAlpha EDA/`](./CodeAlpha%20EDA) | Statistical Analysis | Performed data quality audits, IQR outlier checks, skewness analysis, and **ANOVA / Kruskal-Wallis** hypothesis testing with 3 charts. | 
| **Task 3: Data Visualization** | [`CodeAlpha DataVisualization/`](./CodeAlpha%20DataVisualization) | Visual Storytelling | Built **4 publication-grade static charts** (including a 2×2 executive dashboard), an interactive Plotly HTML report, and a **Streamlit web app** (`app.py`). | 
| **Task 4: Sentiment Analysis** | [`CodeAlpha SentimentAnalysis/`](./CodeAlpha%20SentimentAnalysis) | NLP & Emotions | Collected **180 live items** from BBC News RSS & Hacker News, classified sentiment via **VADER & TextBlob**, and detected **8 emotions** with 5 charts. | 

## 2. Repository Structure

```
CodeAlpha tasks/
├── README.md                          # Master repository overview (this file)
├── .gitignore                         # Ignores virtual environments & cache files
│
├── CodeAlpha WebScraping/             # Task 1: Web Scraping
│   ├── README.md
│   ├── requirements.txt
│   ├── scripts.py
│   └── data/
│       └── books_scraped.csv
│
├── CodeAlpha EDA/                     # Task 2: Exploratory Data Analysis
│   ├── README.md
│   ├── requirements.txt
│   ├── eda.py
│   ├── data/
│   │   └── books_scraped.csv
│   └── visuals/
│       ├── 01_price_distribution.png
│       ├── 02_rating_distribution.png
│       └── 03_price_by_rating.png
│
├── CodeAlpha DataVisualization/       # Task 3: Data Visualization
│   ├── README.md
│   ├── requirements.txt
│   ├── visualize.py
│   ├── app.py                         # Interactive Streamlit dashboard
│   ├── data/
│   │   └── books_scraped.csv
│   └── visuals/
│       ├── 01_price_tier_donut.png
│       ├── 02_rating_price_heatmap.png
│       ├── 03_best_value_5star_books.png
│       └── 04_executive_dashboard.png
│
└── CodeAlpha SentimentAnalysis/       # Task 4: Sentiment & Emotion Analysis
    ├── README.md
    ├── requirements.txt
    ├── fetch_data.py
    ├── sentiment_analysis.py
    ├── data/
    │   ├── raw_text_data.csv
    │   └── sentiment_results.csv
    └── visuals/
        ├── 01_sentiment_distribution.png
        ├── 02_sentiment_by_source.png
        ├── 03_emotion_distribution.png
        ├── 04_polarity_vs_subjectivity.png
        └── 05_top_sentiment_keywords.png

```

## 3. Tech Stack & Tools

* **Core Language:** Python 3.8+

* **Web Scraping & APIs:** `requests`, `BeautifulSoup4`, `xml.etree.ElementTree`

* **Data Manipulation & Statistics:** `pandas`, `numpy`, `scipy` (One-Way ANOVA, Kruskal-Wallis, Spearman correlation)

* **Data Visualization & Dashboards:** `matplotlib`, `seaborn`, `plotly`, `streamlit`

* **Natural Language Processing (NLP):** `vaderSentiment`, `textblob`

## 4. How to Run Locally

1. **Clone the repository:**

   ```
    git clone https://github.com/dinislams369-pixel/CodeAlpha-tasks.git
   
   ```

2. **Create and activate a shared virtual environment** *(recommended)*:

   * **macOS / Linux:**

     ```
     python3 -m venv venv
     source venv/bin/activate
     
     ```

   * **Windows:**

     ```
     python -m venv venv
     venv\Scripts\activate
     
     ```

3. **Run any task individually:**

   * **Task 1 — Web Scraping:**

     ```
     cd "CodeAlpha WebScraping"
     python3 -m pip install -r requirements.txt
     python3 scripts.py
     
     ```

   * **Task 2 — Exploratory Data Analysis:**

     ```
     cd "../CodeAlpha EDA"
     python3 -m pip install -r requirements.txt
     python3 eda.py
     
     ```

   * **Task 3 — Data Visualization & Streamlit Dashboard:**

     ```
     cd "../CodeAlpha DataVisualization"
     python3 -m pip install -r requirements.txt
     python3 visualize.py
     python3 -m streamlit run app.py
     
     ```

   * **Task 4 — Sentiment & Emotion Analysis:**

     ```
     cd "../CodeAlpha SentimentAnalysis"
     python3 -m pip install -r requirements.txt
     python3 fetch_data.py
     python3 sentiment_analysis.py
     
     ```

## 5. Key Insights Across Tasks

* **Task 1 → 3 (Books Catalog Pipeline):** Across 1,000 scraped books (£10–£60), prices are nearly uniformly distributed with **0 statistical outliers**, and hypothesis testing ($p > 0.05$) confirms that higher star ratings do **not** correspond to higher prices.

* **Task 4 (Live News & Community Sentiment):** Across 180 live items, **BBC World News** leans strongly negative (**73% Negative**), while **Hacker News Comments** (**52% Positive**) and **BBC Tech News** (**47% Positive**) skew optimistic. Emotion lexicon analysis is led by **Anticipation** (30 matches), **Fear** (22), and **Trust** (14).

## 6. Author & Internship Details

* **Intern:** Din Islam Sheikh

* **Program:** Data Analytics Internship — [CodeAlpha](https://www.codealpha.tech/)

* **LinkedIn:** https://www.linkedin.com/in/dinislamsheikh/
