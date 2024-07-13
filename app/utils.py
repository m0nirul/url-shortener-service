import string
import random
import json

def generate_short_url(original_url):
    characters = string.ascii_letters + string.digits
    short_url = ''.join(random.choice(characters) for _ in range(6))
    return short_url

def save_url_mapping(short_url, original_url):
    with open('url_mappings.json', 'a') as file:
        json.dump({short_url: original_url}, file)
        file.write('\n')