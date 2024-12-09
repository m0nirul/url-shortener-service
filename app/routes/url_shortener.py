from flask import request, jsonify
from app.utils import generate_short_url, validate_url
from app.models import UrlModel



@url_shortener_bp.route('/shorten', methods=['POST'])
def shorten_url():
    original_url = request.json.get('url')
    if not validate_url(original_url):
        return jsonify({'error': 'Invalid URL'}), 400
    
    short_url = generate_short_url(original_url)
    url_entry = UrlModel(original_url=original_url, short_url=short_url)
    url_entry.save()
    return jsonify({'short_url': short_url}), 201



@url_shortener_bp.route('/<short_url>', methods=['GET'])
def redirect_to_url(short_url):
    url_entry = UrlModel.find_by_short_url(short_url)
    if url_entry:
        url_entry.increment_click_count()
        return redirect(url_entry.original_url)
    return jsonify({'error': 'URL not found'}), 404