from flask import Blueprint, request, jsonify
from app.utils import is_valid_url
from app.models import Url

url_shortener = Blueprint('url_shortener', __name__)

@url_shortener.route('/shorten', methods=['POST'])
def shorten_url():
    data = request.get_json()
    original_url = data.get('url')
    if not is_valid_url(original_url):
        return jsonify({'error': 'Invalid URL'}), 400
    # Existing code for URL shortening