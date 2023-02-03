from flask import Blueprint, request, jsonify
from app.models import Url
from app import db

url_shortener = Blueprint('url_shortener', __name__)

@url_shortener.route('/shorten', methods=['POST'])
def shorten_url():
    data = request.get_json()
    original_url = data.get('url')
    if not original_url:
        return jsonify({'error': 'URL is required'}), 400
    
    short_url = Url.generate_short_url()
    new_url = Url(original_url=original_url, short_url=short_url)
    db.session.add(new_url)
    db.session.commit()
    
    return jsonify({'short_url': short_url}), 201