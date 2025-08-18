# 🤖 Poster Boy

Poster Boy is a Python application designed to automate the posting of content to various social media platforms. Currently, it supports posting to Reddit and Twitter.

## ✨ Features

- **Multi-Platform Support**: Post to Reddit and Twitter simultaneously.
- **Powerful Config-based Posting**: Define all your posts in a YAML file for automated, repeatable posting workflows.
- **Interactive Mode**: A secondary option for creating and posting content with guided prompts.
- **Markdown Support**: Write post bodies using Markdown.
- **Platform-Specific Features**:
    - **Reddit**: Post to multiple subreddits with optional flair.
    - **Twitter**: Automatically handles character limits.
- **Post History**: Logs successful and failed posts to a CSV file (`post_history.csv`).
- **Rich CLI Experience**: Uses the `rich` library for a more user-friendly command-line interface.

## 🚀 Getting Started

### 1. Installation

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/hariharen9/poster-boy.git
    cd poster-boy
    ```

2.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

### 2. Configuration

1.  **API Credentials**:
    Poster Boy uses environment variables for API credentials. Create a `.env` file in the root directory of the project with the following variables:

    ```
    # Reddit API Credentials
    REDDIT_CLIENT_ID=your_reddit_client_id
    REDDIT_CLIENT_SECRET=your_reddit_client_secret
    REDDIT_USER_AGENT=your_reddit_user_agent
    REDDIT_USERNAME=your_reddit_username
    REDDIT_PASSWORD=your_reddit_password

    # Twitter API Credentials
    TWITTER_API_KEY=your_twitter_api_key
    TWITTER_API_SECRET_KEY=your_twitter_api_secret_key
    TWITTER_ACCESS_TOKEN=your_twitter_access_token
    TWITTER_ACCESS_TOKEN_SECRET=your_twitter_access_token_secret
    ```

    Replace the placeholder values with your actual API credentials.

2.  **Post Configuration (`config/main.yaml`)**:
    For config-based posting, define your posts in `config/main.yaml`. You can specify the title, body (either directly or as a path to a markdown file), and the platforms to post to.

    **Example `config/main.yaml`:**
    ```yaml
    posts:
      - title: "This is the first post from my Python script!"
        body: "post1.md"
        platforms:
          - name: "reddit"
            subreddits:
              - name: "test"
      - title: "This is the second post from my Python script!"
        body: "post2.md"
        platforms:
          - name: "reddit"
            subreddits:
              - name: "python"
                flair: "Showcase"
          - name: "twitter"
    ```

### 3. Usage

#### Config-based Mode (Primary)

To post content based on the `config/main.yaml` file, run the application without any flags:

```bash
python main.py
```

This is the recommended way to use Poster Boy for most use cases.

#### Interactive Mode (Secondary)

For quick, one-off posts, you can use the interactive mode with the `-i` or `--interactive` flag:

```bash
python main.py -i
```

Follow the prompts to enter your post title, body, and select platforms.

## 📁 Project Structure

```
.
├── .env
├── .gitignore
├── config/
│   ├── main.yaml
│   └── posts/
│       ├── post1.md
│       └── post2.md
├── helpers/
│   ├── interactive_mode.py
│   ├── post_history.py
│   └── validation.py
├── main.py
├── platforms/
│   ├── reddit/
│   │   └── reddit_poster.py
│   └── twitter/
│       └── twitter_poster.py
├── post_history.csv
└── requirements.txt
```

## 📦 Dependencies

- `praw`
- `python-dotenv`
- `rich`
- `questionary`
- `PyYAML`
- `tweepy`

## 🙌 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

### Adding a New Platform

To add support for a new platform, you'll need to create a new poster module and integrate it into the main application. Here's a step-by-step guide:

1.  **Create a new platform directory** under `platforms/`.
    For example, to add support for a new platform called `new_platform` create a new directory `platforms/new_platform`

2.  **Create a new poster file**.
    Inside the new platform directory, create a new Python file (e.g., `new_platform_poster.py`). This file will contain the logic for authenticating with the platform's API and posting content.

3.  **Implement the poster logic**.
    The new poster file should contain a function that takes the post data as input and posts it to the platform. The function should also handle authentication and error handling.

    **Example `new_platform_poster.py`:**
    ```python
    from helpers.post_history import log_post

    def post_to_new_platform(post_data):
        # Get API credentials from environment variables
        # Authenticate with the platform's API
        # Post the content
        # Log the post
        pass
    ```

4.  **Update `main.py`**.
    In `main.py`, import the new poster function and add a new condition to the main loop to call the function when the platform is specified in the config file.

    ```python
    # main.py

    from platforms.new_platform.new_platform_poster import post_to_new_platform

    # ...

    for platform in post_data.get("platforms", []):
        if platform.get("name") == "reddit":
            post_to_reddit(post_data)
        elif platform.get("name") == "twitter":
            post_to_twitter(post_data)
        elif platform.get("name") == "new_platform":
            post_to_new_platform(post_data)
    ```

5.  **Update `helpers/interactive_mode.py`**.
    In `helpers/interactive_mode.py`, add the new platform to the `platform_choices` list and add a new condition to the main loop to call the new poster function when the platform is selected in interactive mode.

    ```python
    # helpers/interactive_mode.py

    from platforms.new_platform.new_platform_poster import post_to_new_platform

    # ...

    platform_choices = [
        "Reddit",
        "Twitter",
        "New Platform",
    ]

    # ...

    for platform in platforms:
        if platform.get("name") == "reddit":
            console.print("\n[bold blue]Posting to Reddit...[/bold blue]")
            post_to_reddit(post_data)
        elif platform.get("name") == "twitter":
            console.print("\n[bold blue]Posting to Twitter...[/bold blue]")
            post_to_twitter(post_data)
        elif platform.get("name") == "new_platform":
            console.print("\n[bold blue]Posting to New Platform...[/bold blue]")
            post_to_new_platform(post_data)
    ```

6.  **Update `config/main.yaml`**.
    Add a new entry to the `config/main.yaml` file to specify the new platform.

    ```yaml
    # config/main.yaml

    posts:
      - title: "This is a post to the new platform!"
        body: "This is the body of the post."
        platforms:
          - name: "new_platform"
    ```

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Made with ❤️ by [Hariharen](https://hariharen9.site)