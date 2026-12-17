import html
import os
import re
import sys
import xml.etree.ElementTree as ET
from datetime import datetime, timezone

import pandas as pd
import requests

HEADERS = {"User-Agent": "CodeAlpha-SentimentAnalysis/1.0"}
TIMEOUT = 12

RSS_FEEDS = {
    "BBC World News": "https://feeds.bbci.co.uk/news/world/rss.xml",
    "BBC Business News": "https://feeds.bbci.co.uk/news/business/rss.xml",
    "BBC Tech News": "https://feeds.bbci.co.uk/news/technology/rss.xml",
}


def strip_html(raw: str) -> str:
    if not raw:
        return ""
    unescaped = html.unescape(raw)
    cleaned = re.sub(r"<[^>]+>", " ", unescaped)
    return re.sub(r"\s+", " ", cleaned).strip()


def fetch_rss(source_name: str, url: str) -> list[dict]:
    records = []
    try:
        resp = requests.get(url, headers=HEADERS, timeout=TIMEOUT)
        resp.raise_for_status()
        root = ET.fromstring(resp.content)
        for item in root.findall(".//item"):
            title = strip_html(item.findtext("title", ""))
            desc = strip_html(item.findtext("description", ""))
            link = (item.findtext("link", "") or "").strip()
            pub_date = (item.findtext("pubDate", "") or "").strip()
            combined = f"{title}. {desc}".strip(". ") if desc and desc != title else title
            if len(combined) >= 15:
                records.append({
                    "source": source_name,
                    "source_type": "News",
                    "text": combined,
                    "published_at": pub_date,
                    "url": link,
                })
        print(f"[OK] {source_name}: {len(records)} items")
    except (requests.RequestException, ET.ParseError) as exc:
        print(f"[WARN] Could not fetch {source_name}: {exc}")
    return records


def fetch_hn_stories(limit: int = 40) -> list[dict]:
    records = []
    url = f"https://hn.algolia.com/api/v1/search?tags=front_page&hitsPerPage={limit}"
    try:
        resp = requests.get(url, headers=HEADERS, timeout=TIMEOUT)
        resp.raise_for_status()
        for hit in resp.json().get("hits", []):
            title = strip_html(hit.get("title") or "")
            body = strip_html(hit.get("story_text") or "")
            combined = f"{title}. {body}".strip(". ") if body else title
            obj_id = hit.get("objectID", "")
            link = hit.get("url") or f"https://news.ycombinator.com/item?id={obj_id}"
            if len(combined) >= 15:
                records.append({
                    "source": "Hacker News Stories",
                    "source_type": "Tech News",
                    "text": combined[:600],
                    "published_at": hit.get("created_at", ""),
                    "url": link,
                })
        print(f"[OK] Hacker News Stories: {len(records)} items")
    except requests.RequestException as exc:
        print(f"[WARN] Could not fetch Hacker News Stories: {exc}")
    return records


def fetch_hn_comments(limit: int = 60) -> list[dict]:
    records = []
    url = f"https://hn.algolia.com/api/v1/search_by_date?tags=comment&hitsPerPage={limit}"
    try:
        resp = requests.get(url, headers=HEADERS, timeout=TIMEOUT)
        resp.raise_for_status()
        for hit in resp.json().get("hits", []):
            comment = strip_html(hit.get("comment_text") or "")
            obj_id = hit.get("objectID", "")
            if len(comment) >= 30:
                records.append({
                    "source": "Hacker News Comments",
                    "source_type": "Social / Community",
                    "text": comment[:600],
                    "published_at": hit.get("created_at", ""),
                    "url": f"https://news.ycombinator.com/item?id={obj_id}",
                })
        print(f"[OK] Hacker News Comments: {len(records)} items")
    except requests.RequestException as exc:
        print(f"[WARN] Could not fetch Hacker News Comments: {exc}")
    return records


def main():
    os.makedirs("data", exist_ok=True)
    all_records = []

    for name, feed_url in RSS_FEEDS.items():
        all_records.extend(fetch_rss(name, feed_url))

    all_records.extend(fetch_hn_stories(limit=40))
    all_records.extend(fetch_hn_comments(limit=60))

    if not all_records:
        print("\nNo live records fetched. Check your internet connection or supply a CSV directly to sentiment_analysis.py.")
        sys.exit(1)

    df = pd.DataFrame(all_records).drop_duplicates(subset=["text"]).reset_index(drop=True)
    df["fetched_utc"] = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
    output_path = "data/raw_text_data.csv"
    df.to_csv(output_path, index=False)

    print(f"\nSaved {len(df)} unique items across {df['source'].nunique()} sources to {output_path}")


if __name__ == "__main__":
    main()
