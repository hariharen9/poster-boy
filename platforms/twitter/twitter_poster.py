import tweepy
import os
from rich.console import Console
from helpers.post_history import log_post

console = Console()

def get_twitter_api():
    """Authenticates with the Twitter API and returns an API object."""
    required_env_vars = [
        "TWITTER_API_KEY",
        "TWITTER_API_SECRET_KEY",
        "TWITTER_ACCESS_TOKEN",
        "TWITTER_ACCESS_TOKEN_SECRET",
    ]
    missing_vars = [var for var in required_env_vars if not os.getenv(var)]

    if missing_vars:
        console.print(f"Missing required Twitter environment variables: {', '.join(missing_vars)}", style="bold red")
        console.print("Please update your .env file with the required Twitter credentials.", style="bold red")
        return None

    try:
        auth = tweepy.OAuth1UserHandler(
            os.getenv("TWITTER_API_KEY"),
            os.getenv("TWITTER_API_SECRET_KEY"),
            os.getenv("TWITTER_ACCESS_TOKEN"),
            os.getenv("TWITTER_ACCESS_TOKEN_SECRET"),
        )
        api = tweepy.API(auth)
        api.verify_credentials()
        console.print("Successfully authenticated with Twitter.", style="green")
        return api
    except Exception as e:
        console.print(f"An error occurred during Twitter authentication: {e}", style="bold red")
        return None

def post_to_twitter(post_data):
    """Posts content to Twitter."""
    api = get_twitter_api()
    if not api:
        return

    title = post_data.get("title", "")
    body_txt = post_data.get("body_txt", "")
    body_md = post_data.get("body_md", "")

    # Use body_txt if available, otherwise use body_md
    body = body_txt if body_txt else body_md
    
    # Combine title and body for the tweet content
    tweet = f"{title}\n\n{body}"

    # Truncate tweet if it exceeds Twitter's character limit
    if len(tweet) > 280:
        console.print("Tweet exceeds 280 characters. Truncating...", style="yellow")
        tweet = tweet[:277] + "..."

    try:
        status = api.update_status(tweet)
        post_url = f"https://twitter.com/{status.user.screen_name}/status/{status.id_str}"
        console.print(f"Successfully posted to Twitter! \nPost URL: {post_url}\n", style="green")
        log_post("twitter", status.user.screen_name, title, "success", post_url)
    except Exception as e:
        console.print(f"An error occurred while posting to Twitter: {e}", style="bold red")
        log_post("twitter", "N/A", title, "failed", error_message=str(e))