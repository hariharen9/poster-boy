from rich.console import Console
from rich.prompt import Prompt, Confirm
from platforms.reddit.reddit_poster import post_to_reddit

console = Console()

def get_post_details():
    title = Prompt.ask("Enter the post title")
    console.print("Enter the post body (markdown supported). Type 'END' on a new line to finish.", style="italic")
    body_lines = []
    while True:
        line = console.input("")
        if line.strip().upper() == "END":
            break
        body_lines.append(line)
    body = "\n".join(body_lines)
    return title, body

def get_platform_details():
    platforms = []
    while True:
        add_platform = Confirm.ask("Add a platform to post to?", default=True)
        if not add_platform:
            break
        platform_name = Prompt.ask("Enter the platform name (e.g., reddit)", choices=["reddit"], default="reddit")
        if platform_name == "reddit":
            subreddits = []
            while True:
                add_subreddit = Confirm.ask("Add a subreddit?", default=True)
                if not add_subreddit:
                    break
                subreddit_name = Prompt.ask("Enter the subreddit name (e.g., test)")
                flair = Prompt.ask("Enter flair text (optional)")
                subreddits.append({"name": subreddit_name, "flair": flair})
            platforms.append({"name": "reddit", "subreddits": subreddits})
    return platforms

def interactive_mode():
    console.print("--- Interactive Post Creation ---", style="bold blue")
    title, body = get_post_details()
    platforms = get_platform_details()

    post_data = {
        "title": title,
        "body_md": body,
        "platforms": platforms
    }

    if Confirm.ask("Do you want to post this content?", default=True):
        for platform in platforms:
            if platform.get("name") == "reddit":
                post_to_reddit(post_data)