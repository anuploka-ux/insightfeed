import json
from dataclasses import asdict

from src.models import Post

def save_posts(posts,path):
    records = [asdict(post) for post in posts]
    with open(path,"w",encoding="utf-8") as file:
        json.dump(records,file,indent=2)

def load_posts(path):
    with open(path,encoding = "utf-8") as file:
        records = json.load(file)

    posts = []
    for record in records:
        try:
            if not isinstance(record["likes"], int):
                raise ValueError(f"likes must be a number, got {record['likes']!r}")
            posts.append(Post(**record))
        except (KeyError, TypeError, ValueError) as error:
            print(f"Skipping bad record {record}: {error}")
    return posts

if __name__ == "__main__":
    sample = [
        Post(id=1, author="anup", text="python is fun", likes=12, created_at="2026-12-16", comments=3),
        Post(id=2, author="priya", text="data pipelines rock", likes=30, created_at="2026-12-16", comments=2),
        Post(id=6, author="sara", text="search ranking intro", likes=40, created_at="2026-12-16"),
    ]
    save_posts(sample, "data/sample_posts.json")
    loaded = load_posts("data/sample_posts.json")
    print(f"Loaded {len(loaded)} posts")
    for post in loaded:
        print(post.id, post.author, post.likes, type(post.likes).__name__)