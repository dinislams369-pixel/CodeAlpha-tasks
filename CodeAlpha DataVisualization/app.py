import math
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(
    page_title="Books Analytics Dashboard",
    page_icon="📚",
    layout="wide",
)

TIER_LABELS = ["Budget (£10–£20)", "Mid-Range (£20–£40)", "Premium (£40–£60)"]
TIER_COLORS = {
    "Budget (£10–£20)": "#4C72B0",
    "Mid-Range (£20–£40)": "#55A868",
    "Premium (£40–£60)": "#C44E52",
}


@st.cache_data
def load_data() -> pd.DataFrame:
    df = pd.read_csv("data/books_scraped.csv")
    df["Price_Tier"] = pd.cut(df["Price_GBP"], bins=[0, 20, 40, 65], labels=TIER_LABELS)
    return df


df = load_data()

# --- Header ---
st.title("Books to Scrape — Interactive Dashboard")
st.caption("CodeAlpha Data Analytics • Task 3: Interactive exploration of 1,000 scraped books")

# --- Sidebar Filters ---
st.sidebar.header("Filters")

all_ratings = sorted(df["Rating"].unique().tolist())
selected_ratings = st.sidebar.multiselect(
    "Star Rating",
    options=all_ratings,
    default=all_ratings,
    format_func=lambda r: f"{r} ★",
)

selected_tiers = st.sidebar.multiselect(
    "Price Tier",
    options=TIER_LABELS,
    default=TIER_LABELS,
)

min_price = float(math.floor(df["Price_GBP"].min()))
max_price = float(math.ceil(df["Price_GBP"].max()))
price_range = st.sidebar.slider(
    "Price Range (£)",
    min_value=min_price,
    max_value=max_price,
    value=(min_price, max_price),
    step=1.0,
)

search_query = st.sidebar.text_input("Search Book Title", placeholder="e.g., History, Light, Guide")

# --- Apply Filters ---
filtered_df = df[
    df["Rating"].isin(selected_ratings)
    & df["Price_Tier"].isin(selected_tiers)
    & df["Price_GBP"].between(price_range[0], price_range[1])
].copy()

if search_query:
    filtered_df = filtered_df[
        filtered_df["Title"].str.contains(search_query, case=False, na=False, regex=False)
    ]

if filtered_df.empty:
    st.warning("No books match your current filters. Adjust the controls in the sidebar.")
    st.stop()

# --- KPI Row ---
k1, k2, k3, k4 = st.columns(4)
k1.metric(
    "Books Shown",
    f"{len(filtered_df):,}",
    f"{len(filtered_df) / len(df) * 100:.1f}% of catalog",
    delta_color="off",
)
k2.metric("Average Price", f"£{filtered_df['Price_GBP'].mean():.2f}")
k3.metric("Average Rating", f"{filtered_df['Rating'].mean():.2f} / 5")
k4.metric(
    "Price Span",
    f"£{filtered_df['Price_GBP'].min():.2f} – £{filtered_df['Price_GBP'].max():.2f}",
)

st.divider()

# --- Row 1: Distribution & Price Tier Share ---
c1, c2 = st.columns(2)

with c1:
    fig_hist = px.histogram(
        filtered_df,
        x="Price_GBP",
        nbins=25,
        title="Price Distribution (GBP)",
        labels={"Price_GBP": "Price (£)", "count": "Books"},
        color_discrete_sequence=["#4C72B0"],
    )
    fig_hist.add_vline(
        x=filtered_df["Price_GBP"].mean(),
        line_dash="dash",
        line_color="#C44E52",
        annotation_text=f"Mean: £{filtered_df['Price_GBP'].mean():.2f}",
        annotation_position="top right",
    )
    fig_hist.update_layout(bargap=0.05, template="plotly_white", yaxis_title="Books")
    st.plotly_chart(fig_hist, use_container_width=True)

with c2:
    tier_counts = (
        filtered_df["Price_Tier"]
        .value_counts()
        .reindex(TIER_LABELS, fill_value=0)
        .rename_axis("Price_Tier")
        .reset_index(name="Count")
    )
    fig_donut = px.pie(
        tier_counts,
        names="Price_Tier",
        values="Count",
        hole=0.48,
        title="Catalog Share by Price Tier",
        color="Price_Tier",
        color_discrete_map=TIER_COLORS,
    )
    fig_donut.update_traces(textposition="inside", textinfo="percent+label")
    fig_donut.update_layout(showlegend=False, template="plotly_white")
    st.plotly_chart(fig_donut, use_container_width=True)

# --- Row 2: Price Spread & Inventory Heatmap ---
c3, c4 = st.columns(2)

with c3:
    fig_box = px.box(
        filtered_df.sort_values("Rating"),
        x="Rating",
        y="Price_GBP",
        color="Rating",
        title="Price Spread by Star Rating",
        labels={"Rating": "Star Rating", "Price_GBP": "Price (£)"},
    )
    fig_box.update_layout(
        showlegend=False,
        template="plotly_white",
        xaxis=dict(dtick=1),
    )
    st.plotly_chart(fig_box, use_container_width=True)

with c4:
    pivot = pd.crosstab(filtered_df["Rating"], filtered_df["Price_Tier"]).reindex(
        columns=TIER_LABELS, fill_value=0
    )
    pivot.index = [f"{r} ★" for r in pivot.index]
    fig_heat = px.imshow(
        pivot,
        text_auto=True,
        aspect="auto",
        color_continuous_scale="YlGnBu",
        title="Inventory Matrix: Rating vs. Price Tier",
        labels={"x": "Price Tier", "y": "Star Rating", "color": "Books"},
    )
    fig_heat.update_layout(template="plotly_white")
    st.plotly_chart(fig_heat, use_container_width=True)

st.divider()

# --- Tabs: Value Picks & Data Explorer ---
tab_value, tab_data = st.tabs(["Best-Value 5-Star Picks", "Explore Full Dataset"])

with tab_value:
    five_star = filtered_df[filtered_df["Rating"] == 5].nsmallest(10, "Price_GBP").copy()
    if five_star.empty:
        st.info("No 5-star books found in the current filter selection.")
    else:
        five_star["Short_Title"] = five_star["Title"].apply(
            lambda t: t[:42] + "..." if len(t) > 42 else t
        )
        fig_value = px.bar(
            five_star,
            x="Price_GBP",
            y="Short_Title",
            orientation="h",
            text="Price_GBP",
            title="Top 10 Most Affordable 5-Star Books",
            labels={"Price_GBP": "Price (£)", "Short_Title": ""},
            color="Price_GBP",
            color_continuous_scale="Greens_r",
        )
        fig_value.update_traces(texttemplate="£%{text:.2f}", textposition="outside")
        fig_value.update_layout(
            template="plotly_white",
            coloraxis_showscale=False,
            xaxis_range=[0, five_star["Price_GBP"].max() + 5],
            yaxis=dict(autorange="reversed"),
        )
        st.plotly_chart(fig_value, use_container_width=True)

with tab_data:
    display_cols = ["Title", "Price_GBP", "Rating", "Price_Tier", "Availability", "Product_URL"]
    st.dataframe(
        filtered_df[display_cols].sort_values(["Rating", "Price_GBP"], ascending=[False, True]),
        use_container_width=True,
        hide_index=True,
        column_config={
            "Price_GBP": st.column_config.NumberColumn("Price (£)", format="£%.2f"),
            "Rating": st.column_config.NumberColumn("Rating", format="%d ★"),
            "Price_Tier": "Price Tier",
            "Product_URL": st.column_config.LinkColumn("Product Link", display_text="Open Page"),
        },
    )
    csv_bytes = filtered_df[display_cols].to_csv(index=False).encode("utf-8")
    st.download_button(
        label="Download Filtered CSV",
        data=csv_bytes,
        file_name="books_filtered.csv",
        mime="text/csv",
    )
