import urllib.parse

def decode_url(url: str) -> str:
    return urllib.parse.unquote(url)

def encode_url(url: str) -> str:
    return urllib.parse.quote(url, safe='')

# Add this function to handle URL decoding

def safe_decode_url(url: str) -> str:
    try:
        return urllib.parse.unquote(url)
    except Exception as e:
        print(f"Error decoding URL: {e}")
        return url
