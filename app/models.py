from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from . import db

class Url(db.Model):
    id = Column(Integer, primary_key=True)
    original_url = Column(String(500), nullable=False)
    short_url = Column(String(10), unique=True, nullable=False)
    clicks = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)
    click_events = relationship('ClickEvent', backref='url', lazy=True)

class ClickEvent(db.Model):
    id = Column(Integer, primary_key=True)
    url_id = Column(Integer, ForeignKey('url.id'), nullable=False)
    clicked_at = Column(DateTime, default=datetime.utcnow)