from flask import Blueprint, request, jsonify
from app.models import Url
from app import db

url_shortener_bp = Blueprint('url_shortener', __name__)

@url_shortener_bp.route('/shorten', methods=['POST'])
def shorten_url():
    data = request.get_json()
    original_url = data.get('url')
    if not original_url:
        return jsonify({'error': 'URL is required'}), 400
    short_code = Url.generate_short_code()
    new_url = Url(original_url=original_url, short_code=short_code)
    db.session.add(new_url)
    db.session.commit()
    return jsonify({'short_url': f'http://localhost:5000/{short_code}'})

@url_shortener_bp.route('/<short_code>', methods=['GET'])
def redirect_to_url(short_code):
    url = Url.query.filter_by(short_code=short_code).first()
    if url:
        url.click_count += 1
        db.session.commit()
        return jsonify({'original_url': url.original_url})
    return jsonify({'error': 'URL not found'}), 404