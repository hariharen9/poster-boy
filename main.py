import yaml
from dotenv import load_dotenv
from platforms.reddit.reddit_poster import post_to_reddit
from platforms.twitter.twitter_poster import post_to_twitter
from rich.console import Console
import os
from helpers.post_history import initialize_log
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
        body_content = post_data.get("body", "")
        if body_content.endswith(".md"):
            try:
                with open(os.path.join("config/posts", body_content), "r") as f:
                    post_data["body_md"] = f.read()
                    post_data["body_txt"] = ""
            except FileNotFoundError:
                console.print(f"Post file {body_content} not found.", style="bold red")
                continue
        else:
            post_data["body_md"] = body_content
            post_data["body_txt"] = body_content

        for platform in post_data.get("platforms", []):
            if platform.get("name") == "reddit":
                post_to_reddit(post_data)
            elif platform.get("name") == "twitter":
                post_to_twitter(post_data)

if __name__ == "__main__":
    main()
