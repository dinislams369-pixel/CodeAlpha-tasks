import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.graph_objects as go
from plotly.subplots import make_subplots

os.makedirs("visuals", exist_ok=True)
sns.set_theme(style="whitegrid", palette="muted")

df = pd.read_csv("data/books_scraped.csv")
bins = [0, 20, 40, 65]
labels = ["Budget (£10–£20)", "Mid-Range (£20–£40)", "Premium (£40–£60)"]
df["Price_Tier"] = pd.cut(df["Price_GBP"], bins=bins, labels=labels)

# 1. Price Tier Donut Chart
tier_counts = df["Price_Tier"].value_counts().reindex(labels)
colors = ["#4C72B0", "#55A868", "#C44E52"]

fig, ax = plt.subplots(figsize=(7, 6))
wedges, texts, autotexts = ax.pie(
    tier_counts, labels=tier_counts.index, autopct="%1.1f%%", startangle=140,
    colors=colors, pctdistance=0.78,
    wedgeprops={"width": 0.42, "edgecolor": "white", "linewidth": 2}
)
for autotext in autotexts:
    autotext.set_color("white")
    autotext.set_fontweight("bold")
ax.set_title("Catalog Breakdown by Price Tier (1,000 Books)", fontsize=14, fontweight="bold", pad=15)
plt.tight_layout()
plt.savefig("visuals/01_price_tier_donut.png", dpi=300)
plt.close()

# 2. Inventory Concentration Heatmap
pivot = pd.crosstab(df["Rating"], df["Price_Tier"])
plt.figure(figsize=(8, 5))
sns.heatmap(pivot, annot=True, fmt="d", cmap="YlGnBu", linewidths=0.8, cbar_kws={"label": "Number of Books"})
plt.title("Inventory Concentration: Star Rating vs. Price Tier", fontsize=14, fontweight="bold", pad=12)
plt.xlabel("Price Tier")
plt.ylabel("Star Rating")
plt.tight_layout()
plt.savefig("visuals/02_rating_price_heatmap.png", dpi=300)
plt.close()

# 3. Top 10 Best-Value 5-Star Books
top_value = df[df["Rating"] == 5].nsmallest(10, "Price_GBP").copy()
top_value["Short_Title"] = top_value["Title"].apply(lambda x: x[:35] + "..." if len(x) > 35 else x)

plt.figure(figsize=(10, 6))
ax = sns.barplot(data=top_value, y="Short_Title", x="Price_GBP", palette="Greens_r", hue="Short_Title", legend=False)
for container in ax.containers:
    ax.bar_label(container, fmt="£%.2f", padding=4, fontweight="bold")
plt.title("Top 10 Most Affordable 5-Star Books (Best Value Picks)", fontsize=14, fontweight="bold", pad=12)
plt.xlabel("Price (£)")
plt.ylabel("")
plt.xlim(0, top_value["Price_GBP"].max() + 4)
plt.tight_layout()
plt.savefig("visuals/03_best_value_5star_books.png", dpi=300)
plt.close()

# 4. Static 2x2 Executive Dashboard
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle("Books to Scrape — Executive Visual Dashboard", fontsize=18, fontweight="bold", y=0.98)

sns.histplot(df["Price_GBP"], bins=20, kde=True, color="#4C72B0", ax=axes[0, 0])
axes[0, 0].axvline(df["Price_GBP"].mean(), color="red", linestyle="--", label=f"Mean: £{df['Price_GBP'].mean():.2f}")
axes[0, 0].set_title("Price Distribution (GBP)", fontweight="bold")
axes[0, 0].set_xlabel("Price (£)")
axes[0, 0].legend()

sns.countplot(x="Rating", data=df, palette="viridis", hue="Rating", legend=False, ax=axes[0, 1])
axes[0, 1].set_title("Book Count by Star Rating", fontweight="bold")
axes[0, 1].set_xlabel("Star Rating (1–5)")
axes[0, 1].set_ylabel("Count")

avg_price = df.groupby("Rating")["Price_GBP"].mean().reset_index()
sns.lineplot(data=avg_price, x="Rating", y="Price_GBP", marker="o", linewidth=2.5, color="#C44E52", ax=axes[1, 0])
axes[1, 0].set_title("Average Price Across Star Ratings", fontweight="bold")
axes[1, 0].set_xlabel("Star Rating (1–5)")
axes[1, 0].set_ylabel("Average Price (£)")
axes[1, 0].set_ylim(25, 45)

sns.heatmap(pivot, annot=True, fmt="d", cmap="YlGnBu", cbar=False, ax=axes[1, 1])
axes[1, 1].set_title("Inventory Matrix (Rating vs. Price Tier)", fontweight="bold")
axes[1, 1].set_xlabel("Price Tier")
axes[1, 1].set_ylabel("Star Rating")

plt.tight_layout(rect=[0, 0, 1, 0.95])
plt.savefig("visuals/04_executive_dashboard.png", dpi=300)
plt.close()

# 5. Interactive Plotly Dashboard
fig_plotly = make_subplots(
    rows=2, cols=2,
    subplot_titles=("Price Distribution (GBP)", "Catalog Share by Price Tier",
                    "Price Spread by Star Rating", "Book Count by Star Rating"),
    specs=[[{"type": "xy"}, {"type": "domain"}], [{"type": "xy"}, {"type": "xy"}]]
)
fig_plotly.add_trace(go.Histogram(x=df["Price_GBP"], nbinsx=25, marker_color="#4C72B0", name="Price"), row=1, col=1)
fig_plotly.add_trace(go.Pie(labels=tier_counts.index, values=tier_counts.values, hole=0.45, name="Tier"), row=1, col=2)
for r in sorted(df["Rating"].unique()):
    fig_plotly.add_trace(go.Box(y=df[df["Rating"] == r]["Price_GBP"], name=f"{r}★"), row=2, col=1)
rating_counts = df["Rating"].value_counts().sort_index()
fig_plotly.add_trace(go.Bar(x=[f"{r} Star" for r in rating_counts.index], y=rating_counts.values, marker_color="#55A868", name="Count"), row=2, col=2)

fig_plotly.update_layout(title_text="Books to Scrape — Interactive Data Visualization Dashboard", height=800, showlegend=False, template="plotly_white")
fig_plotly.write_html("visuals/interactive_dashboard.html")

print("Done! Generated 4 static PNG charts and 1 interactive HTML dashboard in visuals/")
