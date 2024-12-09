import re
from urllib.parse import urlparse



def generate_short_url(original_url):
    # Dummy implementation for generating short URL
    return 'short_' + original_url[-5:]



def validate_url(url):
    parsed = urlparse(url)
    return bool(parsed.netloc) and bool(parsed.scheme)



def encode_url(url):
    # Encode URL to handle special characters
    return re.sub(r'[^a-zA-Z0-9]', '', url)