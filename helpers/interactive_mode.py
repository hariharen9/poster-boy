from rich.console import Console
from rich.prompt import Prompt, Confirm
from rich.panel import Panel
from rich.text import Text
import questionary
import os
from platforms.reddit.reddit_poster import post_to_reddit
from platforms.twitter.twitter_poster import post_to_twitter

console = Console()

def get_post_details():
    """Gets post title and body from the user."""
    title = Prompt.ask("[bold cyan]Enter the post title[/bold cyan]")
    while not title:
        console.print("Title cannot be empty.", style="bold red")
        title = Prompt.ask("[bold cyan]Enter the post title[/bold cyan]")

    console.print("[italic]Enter the post body (markdown supported). Type 'END' on a new line to finish.[/italic]")
    body_lines = []
    while True:
        line = console.input("")
        if line.strip().upper() == "END":
            break
        body_lines.append(line)
    body = "\n".join(body_lines)
    return title, body

def get_platform_details():
    """Gets platform and subreddit details from the user."""
    platforms = []
    
    platform_choices = [
        "Reddit",
        "Twitter",
    ]

    selected_platforms = questionary.checkbox(
        "Select platforms to post to:",
        choices=platform_choices
    ).ask()

    if not selected_platforms:
        return []

    if "Reddit" in selected_platforms:
        subreddits = []
        while True:
            subreddit_name = Prompt.ask("[bold cyan]Enter the subreddit name (e.g., test)[/bold cyan]")
            while not subreddit_name:
                console.print("Subreddit name cannot be empty.", style="bold red")
                subreddit_name = Prompt.ask("[bold cyan]Enter the subreddit name (e.g., test)[/bold cyan]")

            flair = Prompt.ask("[bold cyan]Enter flair text (optional)[/bold cyan]")
            subreddits.append({"name": subreddit_name, "flair": flair})
            if not Confirm.ask("[bold cyan]Add another subreddit?[/bold cyan]", default=False):
                break
        platforms.append({"name": "reddit", "subreddits": subreddits})

    if "Twitter" in selected_platforms:
        platforms.append({"name": "twitter"})
        
    return platforms

def display_summary(title, body, platforms):
    """Displays a summary of the post."""
    summary = Text()
    summary.append("Title: ", style="bold green")
    summary.append(title)
    summary.append("\n\nBody:\n", style="bold green")
    summary.append(body)
    summary.append("\n\nPlatforms:\n", style="bold green")
    for platform in platforms:
        summary.append(f"- {platform['name'].capitalize()}\n", style="bold blue")
        if platform['name'] == 'reddit':
            for subreddit in platform['subreddits']:
                summary.append(f"  - Subreddit: {subreddit['name']}\n", style="cyan")
                if subreddit['flair']:
                    summary.append(f"    Flair: {subreddit['flair']}\n", style="cyan")

    console.print(Panel(summary, title="[bold yellow]Post Summary[/bold yellow]", border_style="yellow"))

def interactive_mode():
    """Runs the interactive post creation mode."""
    os.system('cls' if os.name == 'nt' else 'clear')
    console.print("--- [bold blue]Interactive Post Creation[/bold blue] ---")
    
    title, body = get_post_details()
    platforms = get_platform_details()

    if not platforms:
        console.print("No platforms selected. Exiting.", style="bold red")
        return

    display_summary(title, body, platforms)

    post_data = {
        "title": title,
        "body_md": body,
        "body_txt": body,
        "platforms": platforms
    }

    if Confirm.ask("[bold yellow]Do you want to post this content?[/bold yellow]", default=True):
        for platform in platforms:
            if platform.get("name") == "reddit":
                console.print("\n[bold blue]Posting to Reddit...[/bold blue]")
                post_to_reddit(post_data)
            elif platform.get("name") == "twitter":
                console.print("\n[bold blue]Posting to Twitter...[/bold blue]")
                post_to_twitter(post_data)
    else:
        console.print("Posting cancelled.", style="bold red")
