from flask import Blueprint, request, jsonify
from app.utils import generate_short_url, save_url_mapping

url_shortener_bp = Blueprint('url_shortener', __name__)

@url_shortener_bp.route('/shorten', methods=['POST'])
def shorten_url():
    data = request.json
    original_url = data.get('url')
    if not original_url:
        return jsonify({'error': 'URL is required'}), 400
    short_url = generate_short_url(original_url)
    save_url_mapping(short_url, original_url)
    return jsonify({'short_url': short_url}), 201