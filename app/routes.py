from flask import Blueprint
from app.routes.url_shortener import url_shortener_bp

def init_app(app):
    app.register_blueprint(url_shortener_bp, url_prefix='/api')