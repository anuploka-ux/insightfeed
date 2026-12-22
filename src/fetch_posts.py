import json
import os
import urllib.request
import urllib.error
import argparse

from src.models import Post

API_URL = "https://jsonplaceholder.typicode.com/posts"
RAW_PATH = "data/raw/posts.json"


def fetch_posts(url=API_URL):
    try:
        with urllib.request.urlopen(url, timeout=10) as response:
            raw_text = response.read().decode("utf-8")
    except (urllib.error.URLError, TimeoutError) as error:
        print(f"Fetch failed: {error}")
        return []

    os.makedirs("data/raw", exist_ok=True)
    with open(RAW_PATH, "w", encoding="utf-8") as file:
        file.write(raw_text)

    return json.loads(raw_text)


def to_post(record):
    return Post(
        id=record["id"],
        author=f"user-{record['userId']}",
        text=record["title"],
        likes=0,
        created_at="2026-12-22",
        comments=0,
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Fetch posts from an API")
    parser.add_argument("--url", default=API_URL, help="API URL to fetch posts from")
    args = parser.parse_args()

    records = fetch_posts(args.url)
    print(f"Fetched {len(records)} posts")
    if records:
        print(records[0]["id"], records[0]["userId"], records[0]["title"])
        for record in records[:5]:
            print(to_post(record))