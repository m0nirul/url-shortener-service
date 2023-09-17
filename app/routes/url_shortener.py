from flask import Blueprint, request, jsonify
from app.models import Url
from app.utils import is_valid_url

url_shortener_bp = Blueprint('url_shortener', __name__)

@url_shortener_bp.route('/shorten', methods=['POST'])
def shorten_url():
    data = request.get_json()
    original_url = data.get('url')

    if not is_valid_url(original_url):
        return jsonify({'error': 'Invalid URL'}), 400

    # Existing code to shorten the URL...