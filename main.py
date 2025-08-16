import yaml
from dotenv import load_dotenv
from platforms.reddit.reddit_poster import post_to_reddit
from rich.console import Console
import os
from helpers.post_history import initialize_log, log_post
from helpers.interactive_mode import interactive_mode
import argparse

console = Console()
load_dotenv()

def main():
    parser = argparse.ArgumentParser(description="A cross-platform poster boy.")
    parser.add_argument("-i", "--interactive", action="store_true", help="Run in interactive mode.")
    args = parser.parse_args()

    if args.interactive:
        interactive_mode()
        return

    try:
        with open("config/main.yaml", "r") as f:
            config = yaml.safe_load(f)
    except FileNotFoundError:
        console.print("config/main.yaml not found.", style="bold red")
        return

    posts = config.get("posts", [])

    initialize_log()

    for post_data in posts:
        try:
            with open(os.path.join("config/posts", post_data.get("body")), "r") as f:
                post_data["body_md"] = f.read()
        except FileNotFoundError:
            console.print(f"Post file {post_data.get('body')} not found.", style="bold red")
            continue

        for platform in post_data.get("platforms", []):
            if platform.get("name") == "reddit":
                post_to_reddit(post_data)

if __name__ == "__main__":
    main()
