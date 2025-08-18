import praw
import os
from rich.console import Console
from helpers.post_history import log_post
import time
from prawcore.exceptions import PrawcoreException

console = Console()

def get_reddit_instance():
    required_env_vars = [
        "REDDIT_CLIENT_ID",
        "REDDIT_CLIENT_SECRET",
        "REDDIT_USER_AGENT",
        "REDDIT_USERNAME",
        "REDDIT_PASSWORD",
    ]
    missing_vars = [var for var in required_env_vars if not os.getenv(var)]

    if missing_vars:
        console.print(f"Missing required environment variables: {', '.join(missing_vars)}", style="bold red")
        console.print("Please create a .env file with the required credentials.", style="bold red")
        return None

    return praw.Reddit(
        client_id=os.getenv("REDDIT_CLIENT_ID"),
        client_secret=os.getenv("REDDIT_CLIENT_SECRET"),
        user_agent=os.getenv("REDDIT_USER_AGENT"),
        username=os.getenv("REDDIT_USERNAME"),
        password=os.getenv("REDDIT_PASSWORD"),
    )

def get_flair_id(subreddit, flair_text):
    if not flair_text:
        return None
    try:
        flair_choices = subreddit.flair.link_templates
        for flair in flair_choices:
            if flair['text'].lower() == flair_text.lower():
                return flair['id']
    except PrawcoreException as e:
        console.print(f"An error occurred while fetching flairs for r/{subreddit.display_name}: {e}", style="bold red")
    return None

def submit_post(subreddit, title, body_md, flair_id, retries=3, delay=5):
    for i in range(retries):
        try:
            if flair_id:
                submission = subreddit.submit(title, selftext=body_md, flair_id=flair_id)
            else:
                submission = subreddit.submit(title, selftext=body_md)
            console.print(f"Successfully posted to r/{subreddit.display_name}! \nPost URL: {submission.url}\n", style="green")
            log_post("reddit", subreddit.display_name, title, "success", submission.url)
            return
        except PrawcoreException as e:
            if i < retries - 1:
                console.print(f"An error occurred while posting to r/{subreddit.display_name}: {e}. Retrying in {delay} seconds...", style="yellow")
                time.sleep(delay)
                delay *= 2
            else:
                console.print(f"An error occurred while posting to r/{subreddit.display_name}: {e}\n", style="red")
                log_post("reddit", subreddit.display_name, title, "failed", error_message=str(e))
        except Exception as e:
            console.print(f"An unexpected error occurred: {e}", style="bold red")
            log_post("reddit", subreddit.display_name, title, "failed", error_message=str(e))
            break

def post_to_reddit(post_data):
    reddit = get_reddit_instance()
    if not reddit:
        return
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
                    flair_id = get_flair_id(subreddit, flair_text)
                    submit_post(subreddit, title, body_md, flair_id)
                except PrawcoreException as e:
                    console.print(f"An error occurred while processing subreddit r/{subreddit_name}: {e}\n", style="red")
                    log_post("reddit", subreddit_name, title, "failed", error_message=str(e))
                except Exception as e:
                    console.print(f"An unexpected error occurred: {e}", style="bold red")
                    log_post("reddit", subreddit_name, title, "failed", error_message=str(e))