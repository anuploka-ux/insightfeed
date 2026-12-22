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
