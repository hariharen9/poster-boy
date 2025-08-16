# Poster Boy

Poster Boy is a Python application designed to automate the posting of content to various social media platforms. Currently, it supports posting to Reddit.

## Features

- **Interactive Mode**: Create and post content with guided prompts.
- **Markdown Support**: Write post bodies using Markdown.
- **Reddit Integration**: Post to specified subreddits with optional flair.
- **Post History**: Logs successful and failed posts.

## Installation

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/your-username/poster-boy.git
    cd poster-boy
    ```

2.  **Create a virtual environment** (recommended):
    ```bash
    python -m venv venv
    .\venv\Scripts\activate  # On Windows
    # source venv/bin/activate  # On macOS/Linux
    ```

3.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

## Configuration

Poster Boy uses environment variables for API credentials. Create a `.env` file in the root directory of the project with the following variables:

```
REDDIT_CLIENT_ID=your_reddit_client_id
REDDIT_CLIENT_SECRET=your_reddit_client_secret
REDDIT_USER_AGENT=your_reddit_user_agent
REDDIT_USERNAME=your_reddit_username
REDDIT_PASSWORD=your_reddit_password
```

Replace the placeholder values with your actual Reddit API credentials.

## Usage

To run the application in interactive mode:

```bash
python main.py
```

Follow the prompts to enter your post title, body, and select platforms.

## Project Structure

```
.gitignore
config/
├── main.yaml
└── posts/
    ├── post1.md
    └── post2.md
helpers/
├── interactive_mode.py
├── post_history.py
└── validation.py
main.py
platforms/
└── reddit/
    └── reddit_poster.py
requirements.txt
```

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.