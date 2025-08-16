import praw
import os
from rich.console import Console
from post_history import log_post

console = Console()

def get_reddit_instance():
    return praw.Reddit(
        client_id=os.getenv("REDDIT_CLIENT_ID"),
        client_secret=os.getenv("REDDIT_CLIENT_SECRET"),
        user_agent=os.getenv("REDDIT_USER_AGENT"),
        username=os.getenv("REDDIT_USERNAME"),
        password=os.getenv("REDDIT_PASSWORD"),
    )



def post_to_reddit(post_data):
    reddit = get_reddit_instance()
    title = post_data.get("title")
    body_md = post_data.get("body_md")
    platforms = post_data.get("platforms", [])

    for platform in platforms:
        if platform.get("name") == "reddit":
            subreddits = platform.get("subreddits", [])

            for subreddit_data in subreddits:
                subreddit_name = subreddit_data.get("name")
                flair_text = subreddit_data.get("flair")
                try:
                    subreddit = reddit.subreddit(subreddit_name)
                    selected_flair_id = None

                    if flair_text:
                        try:
                            flair_choices = subreddit.flair.link_templates
                            for flair in flair_choices:
                                if flair['text'].lower() == flair_text.lower():
                                    selected_flair_id = flair['id']
                                    break
                        except Exception as e:
                            console.print(f"An error occurred while fetching flairs for r/{subreddit.display_name}: {e}", style="bold red")

                    try:
                        if selected_flair_id:
                            submission = subreddit.submit(title, selftext=body_md, flair_id=selected_flair_id)
                        else:
                            submission = subreddit.submit(title, selftext=body_md)
                        console.print(f"Successfully posted to r/{subreddit_name}! \nPost URL: {submission.url}\n", style="green")
                        log_post("reddit", subreddit_name, title, "success", submission.url)
                    except Exception as e:
                        console.print(f"An error occurred while posting to r/{subreddit_name}: {e}\n", style="red")
                        log_post("reddit", subreddit_name, title, "failed", error_message=str(e))

                except Exception as e:
                    console.print(f"An error occurred while processing subreddit r/{subreddit_name}: {e}\n", style="red")
                    log_post("reddit", subreddit_name, title, "failed", error_message=str(e))