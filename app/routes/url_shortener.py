from flask import Blueprint, request, jsonify, redirect
from ..models import Url, ClickEvent, db
from ..utils import generate_short_url
from sqlalchemy.exc import IntegrityError

url_shortener_bp = Blueprint('url_shortener', __name__)

@url_shortener_bp.route('/shorten', methods=['POST'])
def shorten_url():
    original_url = request.json.get('url')
    if not original_url:
        return jsonify({'error': 'URL is required'}), 400
    short_url = generate_short_url()
    new_url = Url(original_url=original_url, short_url=short_url)
    db.session.add(new_url)
    try:
        db.session.commit()
    except IntegrityError:
        db.session.rollback()
        return jsonify({'error': 'URL already shortened'}), 400
    return jsonify({'short_url': short_url}), 201

@url_shortener_bp.route('/<short_url>', methods=['GET'])
def redirect_to_url(short_url):
    url = Url.query.filter_by(short_url=short_url).first()
    if url:
        url.clicks += 1
        db.session.commit()
        click_event = ClickEvent(url_id=url.id)
        db.session.add(click_event)
        db.session.commit()
        return redirect(url.original_url)
    return jsonify({'error': 'URL not found'}), 404