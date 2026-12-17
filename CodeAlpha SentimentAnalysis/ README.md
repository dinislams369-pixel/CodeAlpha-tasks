# CodeAlpha — Task 4: Sentiment & Emotion Analysis

## 1. Project Overview

This project is **Task 4 (Sentiment Analysis)** of the **CodeAlpha Data Analytics Internship**. It collects **180 unique live text items** across **5 real-world sources** (BBC News RSS feeds and Hacker News stories/comments), classifies sentiment polarity (**Positive, Negative, Neutral**), detects **8 Plutchik-inspired emotions** via lexicon matching, compares tone across news vs. community discussions, and translates the findings into actionable insights.

## 2. Project Structure

```text
CodeAlpha SentimentAnalysis/
├── README.md                          # Project documentation
├── requirements.txt                   # Python dependencies
├── fetch_data.py                      # Live RSS & Hacker News data collector
├── sentiment_analysis.py              # NLP scoring, emotion lexicon & visual generator
├── data/
│   ├── raw_text_data.csv              # Raw fetched text (180 unique rows)
│   └── sentiment_results.csv          # Enriched dataset with VADER, TextBlob & emotions
└── visuals/
    ├── 01_sentiment_distribution.png
    ├── 02_sentiment_by_source.png
    ├── 03_emotion_distribution.png
    ├── 04_polarity_vs_subjectivity.png
    └── 05_top_sentiment_keywords.png
```

## 3. Tech Stack

| Tool / Library | Purpose |
| :--- | :--- |
| **Python 3** | Core programming language |
| **Requests & ElementTree** | Fetching live BBC RSS feeds and Hacker News Algolia API data |
| **VADER (`vaderSentiment`)** | Rule-based sentiment polarity classification (`compound` score from -1 to +1) |
| **TextBlob** | Secondary polarity cross-check and subjectivity scoring (0 factual to 1 opinionated) |
| **Pandas & NumPy** | Data cleaning, deduplication, aggregation, and CSV export |
| **Matplotlib & Seaborn** | High-resolution (300 DPI) static visualizations |

## 4. Key Findings & Analysis Summary

### Overall Sentiment Distribution (VADER)
* **Total Unique Records Analyzed:** 180 items across 5 sources
* **Negative:** 72 items (**40.0%**)
* **Positive:** 66 items (**36.7%**)
* **Neutral:** 42 items (**23.3%**)
* **Mean Compound Score:** **-0.02** (near-balanced overall, with a large neutral peak at `0.00` from factual headlines)

### Sentiment by Source
* **BBC World News:** Most negative (**73% Negative**, 21% Positive) — driven by conflict, geopolitics, and breaking incidents.
* **BBC Business News:** Moderately negative (**49% Negative**, 35% Positive, 16% Neutral).
* **Hacker News Stories:** Mostly factual/neutral (**67% Neutral**, 22% Positive, 11% Negative).
* **BBC Tech News:** Optimistic lean (**47% Positive**, 33% Neutral, 20% Negative).
* **Hacker News Comments:** Most positive community voice (**52% Positive**, 32% Negative, 16% Neutral).

### Emotion Lexicon Detection (115 Total Keyword Matches)
| Emotion | Keyword Matches |
| :--- | :---: |
| **Anticipation** | 30 |
| **Fear** | 22 |
| **Trust** | 14 |
| **Joy** | 13 |
| **Sadness** | 13 |
| **Anger** | 13 |
| **Surprise** | 6 |
| **Disgust** | 4 |

### Top Keywords & Subjectivity Insights
* **Positive Text Themes:** Human connection and technology (`friend`, `life`, `tech`, `friends`, `give`, `canada`).
* **Negative Text Themes:** Geopolitical events, crime/charges, and infrastructure (`buildings`, `trump`, `russia`, `ukraine`, `charged`, `food`, `india`).
* **Actionable Business/Marketing Takeaways:**
  * **Channel-Aware Messaging:** Tech and community audiences respond well to forward-looking, constructive themes (*Anticipation*, *Trust*, *Joy*).
  * **Crisis & Risk Monitoring:** High *Fear* (22 matches) in world/business news signals an opportunity for reassuring, factual brand communication during volatile news cycles.
  * **Future Enhancement:** Expand the custom stopword list to filter filler tokens like `don`, `never`, and `between` from keyword frequency plots.

## 5. Visualizations

### Overall Sentiment Overview (VADER)
![Overall Sentiment Distribution](visuals/01_sentiment_distribution.png)

### Sentiment Composition by Source (%)
![Sentiment by Source](visuals/02_sentiment_by_source.png)

### Detected Emotion Keyword Matches
![Emotion Distribution](visuals/03_emotion_distribution.png)

### Polarity vs. Subjectivity (VADER vs. TextBlob)
![Polarity vs Subjectivity](visuals/04_polarity_vs_subjectivity.png)

### Top Keywords by Sentiment Class
![Top Sentiment Keywords](visuals/05_top_sentiment_keywords.png)

## 6. How to Run Locally

### Step-by-Step Setup
1. **Navigate to the project directory:**
   ```bash
   cd "CodeAlpha SentimentAnalysis"
   ```
2. **Activate your virtual environment** *(recommended)*:
   ```bash
   source ../venv/bin/activate
   ```
3. **Install dependencies:**
   ```bash
   python3 -m pip install -r requirements.txt
   ```
4. **Fetch live text data (BBC News + Hacker News):**
   ```bash
   python3 fetch_data.py
   ```
5. **Run sentiment & emotion analysis:**
   ```bash
   python3 sentiment_analysis.py
   ```
   *(Optional: pass any custom CSV—such as Amazon reviews—via `python3 sentiment_analysis.py path/to/your_file.csv`.)*

## 7. Author & Internship Details

* **Intern:** Din Islam Sheikh
* **Program:** Data Analytics Internship — [CodeAlpha](https://www.codealpha.tech/)
* **LinkedIn:** https://www.linkedin.com/in/dinislamsheikh/