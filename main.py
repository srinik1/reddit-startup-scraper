from reddit_client import RedditClient
from nlp_processor import NLPProcessor

def main():
    client = RedditClient()
    nlp = NLPProcessor()

    posts = client.fetch_posts("Entrepreneur", limit=3, timeframe="week")

    for post in posts:
        print(f"📌 {post.title} ({post.score} upvotes)")
        print(f"🔗 https://www.reddit.com{post.permalink}")

        comments = client.fetch_comments(post)
        all_text = " ".join([c for c, _ in comments])

        # Clean + extract problem sentences
        clean = nlp.clean_text(all_text)
        problem_sentences = nlp.extract_problem_sentences(clean)

        if problem_sentences:
            print("⚠️ Detected pain points:")
            for ps in problem_sentences[:5]:  # limit output
                print(f" - {ps}")
        else:
            print("✅ No major pain points found.")

        print("-" * 60)

if __name__ == "__main__":
    main()
