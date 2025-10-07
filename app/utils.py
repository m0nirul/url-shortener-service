import re

URL_REGEX = re.compile(r'^(https?:\/\/)?'+'((([a-z\d]([a-z\d-]*[a-z\d])*)\.)+[a-z]{2,}|'+'((\d{1,3}\.){3}\d{1,3}))'+'(\:\d+)?(\/[-a-z\d%_.~+]*)*'+'(\?[;&a-z\d%_.~+=-]*)?'+'(\#[-a-z\d_]*)?$', re.IGNORECASE)

def is_valid_url(url: str) -> bool:
    """Validate the given URL."""
    return re.match(URL_REGEX, url) is not None