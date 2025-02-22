from flask import Blueprint, request, jsonify
from app.utils import shorten_url

url_shortener_bp = Blueprint('url_shortener', __name__)

@url_shortener_bp.route('/shorten', methods=['POST'])
def shorten_url_endpoint():
    data = request.get_json()
    original_url = data.get('url')
    if not original_url:
        return jsonify({'error': 'URL is required'}), 400
    try:
        shortened_url = shorten_url(original_url)
        return jsonify({'shortened_url': shortened_url}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500
