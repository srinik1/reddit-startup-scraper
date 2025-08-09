import os
import praw
from dotenv import load_dotenv

class RedditClient:
    def __init__(self):
        load_dotenv()
        self.reddit = praw.Reddit(
            client_id=os.getenv("REDDIT_CLIENT_ID"),
            client_secret=os.getenv("REDDIT_CLIENT_SECRET"),
            username=os.getenv("REDDIT_USERNAME"),
            password=os.getenv("REDDIT_PASSWORD"),
            user_agent=os.getenv("REDDIT_USER_AGENT")
        )

    def fetch_posts(self, subreddit_name, limit=5, timeframe="week"):
        subreddit = self.reddit.subreddit(subreddit_name)
        return list(subreddit.top(time_filter=timeframe, limit=limit))

    def fetch_comments(self, post):
        post.comments.replace_more(limit=0)
        # Collect tuples of (comment body, score)
        comments_data = [
            (c.body, c.score)
            for c in post.comments.list()
            if c.body not in ("[deleted]", "[removed]") and len(c.body.split()) > 4
        ]
        # Sort by score (highest first)
        comments_data.sort(key=lambda x: x[1], reverse=True)
        return comments_data
