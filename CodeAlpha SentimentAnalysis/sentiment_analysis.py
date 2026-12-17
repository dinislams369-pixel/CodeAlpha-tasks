import os
import re
import sys
from collections import Counter

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from textblob import TextBlob
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

os.makedirs("data", exist_ok=True)
os.makedirs("visuals", exist_ok=True)
sns.set_theme(style="whitegrid")

STOPWORDS = {
    "the", "and", "for", "that", "this", "with", "from", "have", "has", "had",
    "was", "were", "are", "but", "not", "you", "your", "they", "their", "them",
    "will", "would", "could", "should", "about", "into", "more", "some", "such",
    "than", "then", "when", "what", "which", "who", "how", "all", "any", "can",
    "been", "being", "its", "it's", "just", "like", "also", "over", "after",
    "before", "there", "here", "one", "two", "new", "says", "said", "out", "our",
    "now", "only", "very", "most", "even", "much", "many", "make", "made", "get",
    "got", "use", "using", "used", "don't", "didn't", "doesn't", "can't", "won't",
    "because", "while", "where", "other", "still", "well", "really", "think",
    "know", "going", "want", "need", "something", "actually", "people", "time",
    "year", "years", "first", "way", "bbc", "news", "https", "http", "www", "com",
}

# Lightweight Plutchik-inspired emotion lexicon (exact token matching)
EMOTION_LEXICON = {
    "Joy": {
        "happy", "joy", "love", "loved", "great", "amazing", "awesome", "wonderful",
        "excellent", "fantastic", "delighted", "cheerful", "exciting", "celebrate",
        "celebration", "win", "winning", "best", "beautiful", "enjoy", "enjoyed",
        "glad", "fun", "brilliant", "success", "successful", "thrilled", "proud",
    },
    "Trust": {
        "trust", "reliable", "secure", "security", "safe", "safety", "support",
        "proven", "verified", "honest", "transparent", "strong", "stable", "quality",
        "recommend", "recommended", "helpful", "dependable", "accurate", "respect",
        "protect", "agreement", "partner", "official", "solid", "confidence",
    },
    "Anticipation": {
        "expect", "expected", "future", "upcoming", "plan", "plans", "launch",
        "launching", "soon", "tomorrow", "next", "release", "potential", "hope",
        "hoping", "prepare", "ready", "preview", "growth", "opportunity", "promising",
        "roadmap", "forecast", "predict", "ahead", "wait", "waiting",
    },
    "Surprise": {
        "surprise", "surprised", "surprising", "shock", "shocked", "shocking",
        "unexpected", "sudden", "suddenly", "amazingly", "stunning", "stunned",
        "unbelievable", "wow", "twist", "discover", "discovery", "breakthrough",
        "reveal", "revealed", "mystery", "rare", "bizarre", "dramatic",
    },
    "Fear": {
        "fear", "afraid", "scared", "threat", "threats", "risk", "risks", "danger",
        "dangerous", "warning", "warn", "warns", "crisis", "panic", "worry",
        "worried", "anxious", "anxiety", "attack", "attacks", "vulnerable", "concern",
        "concerned", "terror", "crash", "collapse", "urgent", "emergency",
    },
    "Sadness": {
        "sad", "tragic", "tragedy", "loss", "lost", "grief", "death", "dead", "died",
        "killed", "kill", "pain", "hurt", "sorry", "disappointed", "disappointing",
        "miss", "missed", "fail", "failed", "failure", "struggle", "victim", "victims",
        "cry", "alone", "depressing", "unfortunate", "regret", "poverty", "suffering",
    },
    "Anger": {
        "angry", "anger", "furious", "rage", "outrage", "hate", "hated", "fight",
        "war", "protest", "protests", "blame", "corrupt", "corruption", "scam",
        "fraud", "ban", "banned", "illegal", "punish", "unfair", "frustrated",
        "frustrating", "annoyed", "annoying", "worst", "ridiculous", "attack", "strike",
    },
    "Disgust": {
        "disgust", "disgusting", "terrible", "horrible", "awful", "gross", "sick",
        "toxic", "trash", "garbage", "pathetic", "shame", "shameful", "repulsive",
        "nasty", "broken", "useless", "junk", "rubbish", "atrocious", "vile", "bad",
    },
}

SENTIMENT_COLORS = {
    "Positive": "#2ca02c",
    "Neutral": "#7f7f7f",
    "Negative": "#d62728",
}
SENTIMENT_ORDER = ["Positive", "Neutral", "Negative"]


def detect_column(df: pd.DataFrame, candidates: list[str], fallback: str | None = None) -> str | None:
    lower_map = {col.lower(): col for col in df.columns}
    for cand in candidates:
        if cand in lower_map:
            return lower_map[cand]
    return fallback


def preprocess_tokens(text: str) -> list[str]:
    text = re.sub(r"http\S+|www\.\S+", " ", str(text).lower())
    tokens = re.findall(r"[a-z]{3,}", text)
    return [tok for tok in tokens if tok not in STOPWORDS]


def detect_emotions(tokens: list[str]) -> tuple[dict[str, int], str]:
    counts = {}
    for emotion, vocab in EMOTION_LEXICON.items():
        hits = sum(1 for t in tokens if t in vocab)
        if hits > 0:
            counts[emotion] = hits
    if not counts:
        return {}, "None Detected"
    primary = max(counts.items(), key=lambda item: item[1])[0]
    return counts, primary


def classify_vader(compound: float) -> str:
    if compound >= 0.05:
        return "Positive"
    if compound <= -0.05:
        return "Negative"
    return "Neutral"


def classify_textblob(polarity: float) -> str:
    if polarity > 0.05:
        return "Positive"
    if polarity < -0.05:
        return "Negative"
    return "Neutral"


def load_dataset(path: str) -> pd.DataFrame:
    if not os.path.exists(path):
        print(f"Error: '{path}' not found. Run 'python3 fetch_data.py' first or pass a valid CSV path.")
        sys.exit(1)

    df = pd.read_csv(path)
    text_col = detect_column(
        df,
        ["text", "review_text", "review", "summary", "comment", "comment_text", "body", "headline", "title"],
    )
    if not text_col:
        raise ValueError(f"Could not detect a text column in {list(df.columns)}")

    source_col = detect_column(df, ["source", "source_type", "category", "platform", "product"])
    df = df.copy()
    df["text"] = df[text_col].fillna("").astype(str).str.strip()
    df["source"] = df[source_col].fillna("Dataset").astype(str) if source_col else "Dataset"
    df = df[df["text"].str.len() >= 10].drop_duplicates(subset=["text"]).reset_index(drop=True)
    return df


def main():
    input_path = sys.argv[1] if len(sys.argv) > 1 else "data/raw_text_data.csv"
    df = load_dataset(input_path)
    analyzer = SentimentIntensityAnalyzer()

    # Keep original casing/punctuation for VADER accuracy
    vader_scores = df["text"].apply(analyzer.polarity_scores)
    df["vader_compound"] = vader_scores.apply(lambda s: s["compound"])
    df["vader_pos"] = vader_scores.apply(lambda s: s["pos"])
    df["vader_neu"] = vader_scores.apply(lambda s: s["neu"])
    df["vader_neg"] = vader_scores.apply(lambda s: s["neg"])
    df["sentiment"] = df["vader_compound"].apply(classify_vader)

    tb_results = df["text"].apply(lambda t: TextBlob(t).sentiment)
    df["textblob_polarity"] = tb_results.apply(lambda s: round(s.polarity, 4))
    df["textblob_subjectivity"] = tb_results.apply(lambda s: round(s.subjectivity, 4))
    df["textblob_sentiment"] = df["textblob_polarity"].apply(classify_textblob)

    tokens_series = df["text"].apply(preprocess_tokens)
    df["clean_text"] = tokens_series.apply(lambda toks: " ".join(toks))

    total_emotions = Counter()
    primary_emotions = []
    for toks in tokens_series:
        em_counts, primary = detect_emotions(toks)
        total_emotions.update(em_counts)
        primary_emotions.append(primary)
    df["primary_emotion"] = primary_emotions

    output_csv = "data/sentiment_results.csv"
    df.to_csv(output_csv, index=False)

    # ==========================================================
    # TERMINAL SUMMARY & STRATEGIC INSIGHTS
    # ==========================================================
    print("=" * 65)
    print("TASK 4: SENTIMENT & EMOTION ANALYSIS REPORT")
    print("=" * 65)
    print(f"Input file: {input_path} | Records analyzed: {len(df)} | Sources: {df['source'].nunique()}")

    print("\n1. OVERALL SENTIMENT DISTRIBUTION (VADER)")
    sent_counts = df["sentiment"].value_counts().reindex(SENTIMENT_ORDER, fill_value=0)
    for label, count in sent_counts.items():
        print(f" - {label:8s}: {count:4d} ({count / len(df) * 100:.1f}%)")

    agreement = (df["sentiment"] == df["textblob_sentiment"]).mean() * 100
    print(f"\n   Mean VADER Compound Score: {df['vader_compound'].mean():.3f}")
    print(f"   Mean Subjectivity (TextBlob): {df['textblob_subjectivity'].mean():.3f}")
    print(f"   VADER vs. TextBlob Agreement: {agreement:.1f}%")

    print("\n2. SENTIMENT BY SOURCE (Avg Compound Score)")
    src_summary = (
        df.groupby("source")["vader_compound"]
        .agg(["count", "mean", "median"])
        .round(3)
        .sort_values("mean", ascending=False)
    )
    print(src_summary.to_string())

    print("\n3. EMOTION LEXICON HITS (Across All Text)")
    if total_emotions:
        for emotion, hits in total_emotions.most_common():
            print(f" - {emotion:13s}: {hits} keyword matches")
    else:
        print(" - No lexicon matches detected.")

    print("\n4. SAMPLE HIGH-SIGNAL ITEMS")
    top_pos = df.nlargest(2, "vader_compound")
    top_neg = df.nsmallest(2, "vader_compound")
    print(" Most Positive:")
    for _, row in top_pos.iterrows():
        print(f"   [{row['vader_compound']:+.2f} | {row['source']}] {row['text'][:100]}")
    print(" Most Negative:")
    for _, row in top_neg.iterrows():
        print(f"   [{row['vader_compound']:+.2f} | {row['source']}] {row['text'][:100]}")

    # ==========================================================
    # VISUALIZATIONS (300 DPI)
    # ==========================================================
    # Chart 1: Overall Sentiment Breakdown + Compound Score Histogram
    fig, axes = plt.subplots(1, 2, figsize=(13, 5))
    fig.suptitle("Overall Sentiment Overview (VADER)", fontsize=15, fontweight="bold")

    bars = axes[0].bar(
        sent_counts.index,
        sent_counts.values,
        color=[SENTIMENT_COLORS[s] for s in sent_counts.index],
    )
    axes[0].bar_label(bars, padding=3, fontweight="bold")
    axes[0].set_title("Record Count by Sentiment")
    axes[0].set_ylabel("Number of Items")

    sns.histplot(df["vader_compound"], bins=25, kde=True, color="#4C72B0", ax=axes[1])
    axes[1].axvline(0.05, color="#2ca02c", linestyle="--", label="Positive (+0.05)")
    axes[1].axvline(-0.05, color="#d62728", linestyle="--", label="Negative (-0.05)")
    axes[1].axvline(df["vader_compound"].mean(), color="black", linestyle=":", label=f"Mean ({df['vader_compound'].mean():.2f})")
    axes[1].set_title("Distribution of Compound Sentiment Scores")
    axes[1].set_xlabel("VADER Compound Score (-1 to +1)")
    axes[1].set_ylabel("Frequency")
    axes[1].legend(fontsize=8)

    plt.tight_layout(rect=[0, 0, 1, 0.93])
    plt.savefig("visuals/01_sentiment_distribution.png", dpi=300)
    plt.close()

    # Chart 2: Sentiment Share by Source (100% Stacked Bar)
    ct = pd.crosstab(df["source"], df["sentiment"], normalize="index").reindex(columns=SENTIMENT_ORDER, fill_value=0) * 100
    ct = ct.loc[src_summary.index]

    fig, ax = plt.subplots(figsize=(10, 5.5))
    ct.plot(
        kind="barh",
        stacked=True,
        color=[SENTIMENT_COLORS[c] for c in SENTIMENT_ORDER],
        ax=ax,
        edgecolor="white",
    )
    for container in ax.containers:
        labels = [f"{v:.0f}%" if v >= 8 else "" for v in container.datavalues]
        ax.bar_label(container, labels=labels, label_type="center", color="white", fontweight="bold", fontsize=9)
    ax.set_title("Sentiment Composition by Source (%)", fontsize=14, fontweight="bold", pad=12)
    ax.set_xlabel("Share of Items (%)")
    ax.set_ylabel("")
    ax.set_xlim(0, 100)
    ax.legend(title="Sentiment", bbox_to_anchor=(1.02, 1), loc="upper left")
    plt.tight_layout()
    plt.savefig("visuals/02_sentiment_by_source.png", dpi=300)
    plt.close()

    # Chart 3: Emotion Lexicon Breakdown
    em_df = pd.DataFrame(
        sorted(
            [(em, total_emotions.get(em, 0)) for em in EMOTION_LEXICON.keys()],
            key=lambda x: x[1],
            reverse=True,
        ),
        columns=["Emotion", "Matches"],
    )
    plt.figure(figsize=(9, 5))
    ax = sns.barplot(data=em_df, x="Matches", y="Emotion", hue="Emotion", palette="Spectral", legend=False)
    for container in ax.containers:
        ax.bar_label(container, padding=3, fontweight="bold")
    plt.title("Detected Emotion Keyword Matches (Lexicon Analysis)", fontsize=14, fontweight="bold", pad=12)
    plt.xlabel("Total Keyword Matches")
    plt.ylabel("")
    plt.tight_layout()
    plt.savefig("visuals/03_emotion_distribution.png", dpi=300)
    plt.close()

    # Chart 4: Polarity vs. Subjectivity Scatter Plot
    plt.figure(figsize=(9, 6))
    sns.scatterplot(
        data=df,
        x="vader_compound",
        y="textblob_subjectivity",
        hue="sentiment",
        hue_order=SENTIMENT_ORDER,
        palette=SENTIMENT_COLORS,
        alpha=0.75,
        s=70,
    )
    plt.axvline(0, color="gray", linestyle="--", linewidth=0.9)
    plt.axhline(0.5, color="gray", linestyle=":", linewidth=0.9)
    plt.title("Opinion Strength: VADER Polarity vs. TextBlob Subjectivity", fontsize=14, fontweight="bold", pad=12)
    plt.xlabel("VADER Compound Score (-1 Negative to +1 Positive)")
    plt.ylabel("TextBlob Subjectivity (0 Factual to 1 Opinionated)")
    plt.legend(title="Sentiment")
    plt.tight_layout()
    plt.savefig("visuals/04_polarity_vs_subjectivity.png", dpi=300)
    plt.close()

    # Chart 5: Top Keywords Driving Positive vs. Negative Text
    pos_tokens = [t for toks in tokens_series[df["sentiment"] == "Positive"] for t in toks]
    neg_tokens = [t for toks in tokens_series[df["sentiment"] == "Negative"] for t in toks]
    top_pos_kw = Counter(pos_tokens).most_common(10)
    top_neg_kw = Counter(neg_tokens).most_common(10)

    fig, axes = plt.subplots(1, 2, figsize=(13, 5.5))
    fig.suptitle("Top Keywords by Sentiment Class", fontsize=15, fontweight="bold")

    if top_pos_kw:
        words, counts = zip(*top_pos_kw[::-1])
        axes[0].barh(words, counts, color="#2ca02c")
    axes[0].set_title("Positive Text Keywords")
    axes[0].set_xlabel("Frequency")

    if top_neg_kw:
        words, counts = zip(*top_neg_kw[::-1])
        axes[1].barh(words, counts, color="#d62728")
    axes[1].set_title("Negative Text Keywords")
    axes[1].set_xlabel("Frequency")

    plt.tight_layout(rect=[0, 0, 1, 0.93])
    plt.savefig("visuals/05_top_sentiment_keywords.png", dpi=300)
    plt.close()

    print(f"\nDone! Saved enriched dataset to {output_csv} and 5 charts to visuals/")


if __name__ == "__main__":
    main()
