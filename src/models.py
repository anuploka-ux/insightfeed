from dataclasses import dataclass


@dataclass
class Post:
    id: int
    author: str
    text: str
    likes: int
    created_at: str
    comments: int = 0

    def engagement_score(self):
        return self.likes + 5 * self.comments

post1 = Post(id=1, author="anup", text="python is fun", likes=12, created_at="2026-12-16", comments=3)
post2 = Post(id=2, author="priya", text="data pipelines rock", likes=30, created_at="2026-12-16", comments=2)
post6 = Post(id=6, author="sara", text="search ranking intro", likes=40, created_at="2026-12-16")

print(post1.engagement_score())
print(post2.engagement_score())
print(post6.engagement_score())
print(post6)