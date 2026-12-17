import os
import pandas as pd
import numpy as np
from scipy import stats
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid")
os.makedirs("visuals", exist_ok=True)

# 1. Research Questions
print("=" * 60)
print("1. RESEARCH QUESTIONS")
print("=" * 60)
for q in [
    "Q1: What is the overall price distribution of books in the catalog?",
    "Q2: How are star ratings (1 to 5) distributed across the 1,000 books?",
    "Q3: Do higher-rated books cost significantly more than lower-rated books?",
    "Q4: Are there pricing anomalies, duplicates, or data quality issues?"
]:
    print(f" - {q}")

df = pd.read_csv("data/books_scraped.csv")

# 2. Data Structure & Summary
print("\n" + "=" * 60)
print("2. DATA STRUCTURE & SUMMARY")
print("=" * 60)
print(f"Dataset Shape: {df.shape[0]} rows x {df.shape[1]} columns\n")
print("Data Types:\n", df.dtypes)
print("\nNumerical Summary:\n", df[["Price_GBP", "Rating"]].describe().round(2))
print("\nCategorical Summary:\n", df[["Title", "Availability", "Product_URL"]].describe())

# 3. Data Quality & Issue Detection
print("\n" + "=" * 60)
print("3. DATA QUALITY & ISSUE DETECTION")
print("=" * 60)
print("Missing Values:\n", df.isnull().sum())
print(f"\nExact Duplicate Rows: {df.duplicated().sum()}")
print(f"Duplicate Book Titles: {df['Title'].duplicated().sum()}")
print(f"Unique Availability Values: {df['Availability'].unique().tolist()}")
if df["Availability"].nunique() == 1:
    print(" -> Note: 'Availability' is a constant column (zero variance).")
print(" -> Price sanity check:", "PASSED (all > 0)" if (df["Price_GBP"] > 0).all() else "WARNING: <= 0 found")

# 4. Trends, Patterns & Anomalies
print("\n" + "=" * 60)
print("4. TRENDS, PATTERNS & ANOMALIES")
print("=" * 60)
Q1, Q3 = df["Price_GBP"].quantile(0.25), df["Price_GBP"].quantile(0.75)
IQR = Q3 - Q1
lower, upper = Q1 - 1.5 * IQR, Q3 + 1.5 * IQR
outliers = df[(df["Price_GBP"] < lower) | (df["Price_GBP"] > upper)]

print(f"Price Skewness: {df['Price_GBP'].skew():.3f}")
print(f"IQR Bounds: £{lower:.2f} to £{upper:.2f} | Outliers Detected: {len(outliers)}")

print("\nRating Distribution:")
for rating, count in df["Rating"].value_counts().sort_index().items():
    print(f" {rating} Star(s): {count} books ({count/len(df)*100:.1f}%)")

print("\nAverage Price by Star Rating:")
print(df.groupby("Rating")["Price_GBP"].agg(["count", "mean", "median", "std"]).round(2))

# 5. Hypothesis Testing
print("\n" + "=" * 60)
print("5. HYPOTHESIS TESTING (Rating vs. Price)")
print("=" * 60)
print("H0: Mean book price is the same across all star ratings.")
print("H1: At least one star rating has a significantly different mean price.")

groups = [g["Price_GBP"].values for _, g in df.groupby("Rating")]
f_stat, p_anova = stats.f_oneway(*groups)
h_stat, p_kruskal = stats.kruskal(*groups)
corr, p_corr = stats.spearmanr(df["Rating"], df["Price_GBP"])

print(f"\nOne-Way ANOVA:  F = {f_stat:.4f}, p-value = {p_anova:.4f}")
print(f"Kruskal-Wallis: H = {h_stat:.4f}, p-value = {p_kruskal:.4f}")
print(f"Spearman Corr:  r = {corr:.4f}, p-value = {p_corr:.4f}")
print(" -> Verdict:", "Reject H0 (significant difference)." if p_anova < 0.05 else "Fail to reject H0 (no significant price difference by rating).")

# 6. Visualizations
plt.figure(figsize=(8, 5))
sns.histplot(df["Price_GBP"], bins=25, kde=True, color="#2b7bba")
plt.axvline(df["Price_GBP"].mean(), color="red", linestyle="--", label=f"Mean: £{df['Price_GBP'].mean():.2f}")
plt.title("Distribution of Book Prices (GBP)", fontsize=13, fontweight="bold")
plt.xlabel("Price (£)")
plt.ylabel("Number of Books")
plt.legend()
plt.tight_layout()
plt.savefig("visuals/01_price_distribution.png", dpi=300)
plt.close()

plt.figure(figsize=(8, 5))
ax = sns.countplot(x="Rating", data=df, palette="viridis", hue="Rating", legend=False)
for c in ax.containers:
    ax.bar_label(c, padding=3)
plt.title("Count of Books by Star Rating", fontsize=13, fontweight="bold")
plt.xlabel("Star Rating (1–5)")
plt.ylabel("Number of Books")
plt.tight_layout()
plt.savefig("visuals/02_rating_distribution.png", dpi=300)
plt.close()

plt.figure(figsize=(8, 5))
sns.boxplot(x="Rating", y="Price_GBP", data=df, palette="coolwarm", hue="Rating", legend=False)
plt.title("Book Price Distribution Across Star Ratings", fontsize=13, fontweight="bold")
plt.xlabel("Star Rating (1–5)")
plt.ylabel("Price (£)")
plt.tight_layout()
plt.savefig("visuals/03_price_by_rating.png", dpi=300)
plt.close()

print("\nDone! Saved 3 EDA charts to visuals/")