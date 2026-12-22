from src.models import Post

def test_engagement_score_counts_comments_more():
        post = Post(id=1, author="anup", text="python is fun", likes=12, created_at="2026-12-16", comments=3)
        assert post.engagement_score() == 27

def test_comments_default_to_zero():
            post = Post(id=6, author="sara", text="search ranking intro", likes=40, created_at="2026-12-16")
            assert post.comments ==0
            assert post.engagement_score() == 40