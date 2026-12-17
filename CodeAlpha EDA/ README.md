# CodeAlpha — Task 2: Exploratory Data Analysis (EDA)

## 1. Project Overview

This project is **Task 2 (Exploratory Data Analysis)** of the **CodeAlpha Data Analytics Internship**. It performs a structured statistical and visual exploration of the 1,000-book dataset scraped in Task 1 (`books_scraped.csv`) to uncover pricing distributions, rating patterns, anomalies, and data quality issues.

## 2. Research Questions

Before analyzing the dataset, four core questions were defined:

1. What is the overall price distribution of books in the catalog?
2. How are star ratings (1 to 5) distributed across the 1,000 books?
3. Do higher-rated books cost significantly more than lower-rated books?
4. Are there pricing anomalies, duplicate records, or data quality issues that need attention before further analysis?

## 3. Project Structure

```text
CodeAlpha_EDA/
├── README.md                 # Project documentation
├── requirements.txt          # Python dependencies
├── eda.py                    # Main EDA and hypothesis testing script
├── data/
│   └── books_scraped.csv     # Dataset from Task 1 (1,000 rows × 5 columns)
└── visuals/
    ├── 01_price_distribution.png
    ├── 02_rating_distribution.png
    └── 03_price_by_rating.png
```

## 4. Tech Stack

| Tool / Library | Purpose |
| :--- | :--- |
| **Python 3** | Core programming language |
| **Pandas & NumPy** | Data loading, structural inspection, and summary statistics |
| **SciPy (`scipy.stats`)** | Hypothesis testing (One-Way ANOVA, Kruskal-Wallis, Spearman correlation) |
| **Matplotlib & Seaborn** | Statistical visualizations (histograms, count plots, boxplots) |

## 5. Key Findings & Analysis Summary

* **Data Structure & Quality:**
  * **Shape:** 1,000 rows × 5 columns (`Title`, `Price_GBP`, `Rating`, `Availability`, `Product_URL`).
  * **Missing Values & Duplicates:** 0 missing values and 0 exact duplicate rows; all prices passed sanity checks (`> £0`).
  * **Data Issue Identified:** The `Availability` column contains only a single unique value (`In stock`), meaning it has zero variance and adds no predictive or analytical value for downstream modeling.
* **Price Distribution & Anomalies:**
  * Book prices follow a nearly uniform, symmetric distribution across the catalog (approximately £10 to £60) with near-zero skewness.
  * IQR outlier detection ($Q_1 - 1.5 \times \text{IQR}$ to $Q_3 + 1.5 \times \text{IQR}$) confirms **0 statistical price outliers**.
* **Rating Distribution:**
  * Star ratings (1 to 5) are evenly balanced across the 1,000 books, with no extreme class imbalance.
* **Hypothesis Testing (Rating vs. Price):**
  * **Null Hypothesis ($H_0$):** Mean book price is the same across all star ratings.
  * **Alternative Hypothesis ($H_1$):** At least one star rating has a significantly different mean price.
  * **Result:** Both the One-Way ANOVA and Kruskal-Wallis tests yield $p > 0.05$, and Spearman correlation is near zero. We **fail to reject $H_0$**—higher star ratings do **not** correspond to higher book prices.

## 6. Visualizations

### Price Distribution
![Price Distribution](visuals/01_price_distribution.png)

### Rating Distribution
![Rating Distribution](visuals/02_rating_distribution.png)

### Price Across Star Ratings
![Price by Rating](visuals/03_price_by_rating.png)

## 7. How to Run Locally

### Prerequisites
* Python 3.8 or higher installed on your machine.

### Step-by-Step Setup
1. **Navigate to the project directory:**
   ```bash
   cd CodeAlpha_EDA
   ```
2. **Activate your virtual environment** *(recommended)*:
   ```bash
   source ../venv/bin/activate
   ```
3. **Install dependencies:**
   ```bash
   python3 -m pip install -r requirements.txt
   ```
4. **Run the EDA script:**
   ```bash
   python3 eda.py
   ```
5. **View the results:**
   Check the terminal for the full statistical summary and hypothesis test results, and open the `visuals/` folder to view the three exported charts.

## 8. Author & Internship Details

* **Intern:** Din Islam Sheikh
* **Program:** Data Analytics Internship — [CodeAlpha](https://www.codealpha.tech/)
* **LinkedIn:** https://www.linkedin.com/in/dinislamsheikh/