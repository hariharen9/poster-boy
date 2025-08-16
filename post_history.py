import csv
import os
from datetime import datetime

LOG_FILE = "post_history.csv"

def initialize_log():
    """Initializes the CSV log file with headers if it doesn't exist."""
    if not os.path.exists(LOG_FILE):
        with open(LOG_FILE, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow(["timestamp", "platform", "subreddit", "title", "status", "url", "error_message"])

def log_post(platform, subreddit, title, status, url=None, error_message=None):
    """Logs post data to the CSV file."""
    timestamp = datetime.now().isoformat()
    with open(LOG_FILE, mode='a', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow([timestamp, platform, subreddit, title, status, url, error_message])