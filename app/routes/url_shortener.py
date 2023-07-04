from flask import Blueprint, request, jsonify
from app.models import Url
from app import db
import string
import random

url_shortener = Blueprint('url_shortener', __name__)

@url_shortener.route('/shorten', methods=['POST'])
def shorten_url():
    original_url = request.json['url']
    if not original_url:
        return jsonify({'error': 'URL is required'}), 400
    if not is_valid_url(original_url):
        return jsonify({'error': 'Invalid URL'}), 400
    short_code = generate_short_code()
    new_url = Url(original_url=original_url, short_code=short_code)
    db.session.add(new_url)
    db.session.commit()
    return jsonify({'short_url': f'http://localhost:5000/{short_code}'})

def is_valid_url(url):
    try:
        result = urlparse(url)
        return all([result.scheme, result.netloc])
    except ValueError:
        return False

def generate_short_code(length=6):
    characters = string.ascii_letters + string.digits
    return ''.join(random.choice(characters) for _ in range(length))