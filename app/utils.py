import re


def shorten_url(original_url: str) -> str:
    # Remove special characters and ensure URL is clean
    clean_url = re.sub(r'[^a-zA-Z0-9-]', '', original_url)
    # Implement URL shortening logic here
    shortened_url = clean_url[:6]  # Placeholder logic
    return shortened_url
