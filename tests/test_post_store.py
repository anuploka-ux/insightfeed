import json

from src.models import Post
from src.post_store import load_posts, save_posts


def test_save_and_load_round_trip(tmp_path):
    posts = [
        Post(id=1, author="anup", text="python is fun", likes=12, created_at="2026-12-16", comments=3),
        Post(id=6, author="sara", text="search ranking intro", likes=40, created_at="2026-12-16"),
    ]
    path = tmp_path / "posts.json"
    save_posts(posts, path)
    loaded = load_posts(path)
    assert loaded == posts
    assert isinstance(loaded[0].likes, int)


def test_load_skips_bad_record(tmp_path):
    records = [
        {"id": 1, "author": "anup", "text": "python is fun", "likes": 12, "created_at": "2026-12-16", "comments": 3},
        {"id": 99, "author": "broken", "text": "bad likes value", "likes": "many", "created_at": "2026-12-16", "comments": 0},
    ]
    path = tmp_path / "posts.json"
    path.write_text(json.dumps(records), encoding="utf-8")
    loaded = load_posts(path)
    assert len(loaded) == 1
    assert loaded[0].id == 1