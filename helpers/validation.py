from rich.console import Console

console = Console()

def validate_config(config):
    if "files" not in config:
        console.print("Configuration validation failed: Missing 'files' key.", style="bold red")
        return False
    if not isinstance(config["files"], list):
        console.print("Configuration validation failed: 'files' must be a list.", style="bold red")
        return False
    for file_config in config["files"]:
        if "file" not in file_config:
            console.print("Configuration validation failed: Missing 'file' key in a file config.", style="bold red")
            return False
        if "posts" not in file_config:
            console.print("Configuration validation failed: Missing 'posts' key in a file config.", style="bold red")
            return False
        if not isinstance(file_config["posts"], list):
            console.print("Configuration validation failed: 'posts' must be a list.", style="bold red")
            return False
    return True