# CodeAlpha — Task 3: Data Visualization

## 1. Project Overview

This project is **Task 3 (Data Visualization)** of the **CodeAlpha Data Analytics Internship**. Building on the 1,000-book dataset scraped in Task 1 and analyzed in Task 2 (`books_scraped.csv`), this project transforms raw pricing and rating data into **4 publication-grade static visualizations**, **1 standalone interactive HTML dashboard**, and a **Streamlit interactive web dashboard** to communicate clear, decision-ready insights.

## 2. Project Structure

```
CodeAlpha DataVisualization/
├── README.md                          # Project documentation
├── requirements.txt                   # Python dependencies
├── visualize.py                       # Static charts & Plotly HTML generator
├── app.py                             # Interactive Streamlit dashboard
├── data/
│   └── books_scraped.csv              # Dataset from Task 1 (1,000 rows × 5 columns)
└── visuals/
    ├── 01_price_tier_donut.png
    ├── 02_rating_price_heatmap.png
    ├── 03_best_value_5star_books.png
    ├── 04_executive_dashboard.png
    └── 05_interactive_dashboard.png

```

## 3. Tech Stack

| Tool / Library | Purpose | 
| ----- | ----- | 
| **Python 3** | Core programming language | 
| **Pandas & NumPy** | Data loading, price-tier segmentation, and cross-tabulation | 
| **Matplotlib & Seaborn** | High-resolution (300 DPI) static charts and 2×2 executive dashboard | 
| **Plotly** | Interactive, browser-based visualizations with hover tooltips and zoom | 
| **Streamlit** | Interactive web dashboard with sidebar filters, KPIs, and CSV export | 

## 4. Visual Storytelling & Key Insights

* **Price Tier Segmentation:** Books are grouped into three intuitive tiers—**Budget (£10–£20)**, **Mid-Range (£20–£40)**, and **Premium (£40–£60)**—making catalog distribution clear at a glance.

* **Inventory Concentration:** The Rating vs. Price Tier heatmap shows an even spread of inventory across all rating-price combinations, confirming that higher ratings are not clustered in the premium tier.

* **Actionable Value Discovery:** The *Top 10 Most Affordable 5-Star Books* chart highlights the highest-rated titles available at budget-friendly prices—a direct takeaway for value-focused buyers or promotional curation.

* **Interactive Exploration (`app.py`):** Users can filter books live by star rating, price tier, price range, and title search, inspect KPI cards, explore best-value picks, and download the filtered dataset as a CSV.

## 5. Visualizations

### Catalog Breakdown by Price Tier

### Inventory Concentration: Star Rating vs. Price Tier

### Top 10 Most Affordable 5-Star Books

### Executive 2×2 Visual Dashboard

> **Interactive Views:** Open `visuals/interactive_dashboard.html` in any browser for the standalone Plotly dashboard, or launch `app.py` with Streamlit for full live filtering.

## 6. How to Run Locally

### Prerequisites

* Python 3.8 or higher installed on your machine.

### Step-by-Step Setup

1. **Navigate to the project directory:**

   ```
   cd "CodeAlpha DataVisualization"
   
   ```

2. **Activate your virtual environment** *(recommended)*:

   ```
   source ../venv/bin/activate
   
   ```

3. **Install dependencies:**

   ```
   python3 -m pip install -r requirements.txt
   
   ```

4. **Generate the static charts and HTML dashboard:**

   ```
   python3 visualize.py
   
   ```

   All exported files will be saved in the `visuals/` folder.

5. **Launch the interactive Streamlit dashboard:**

   ```
   python3 -m streamlit run app.py
   
   ```

   Your browser will open automatically at `http://localhost:8501`.

## 7. Author & Internship Details

* **Intern:** Din Islam Sheikh

* **Program:** Data Analytics Internship — [CodeAlpha](https://www.codealpha.tech/)

* **LinkedIn:** https://www.linkedin.com/in/dinislamsheikh/