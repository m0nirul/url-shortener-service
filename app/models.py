from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base
from datetime import datetime

class Url(Base):
    __tablename__ = 'urls'
    id = Column(Integer, primary_key=True, index=True)
    original_url = Column(String, index=True, nullable=False)
    short_url = Column(String, unique=True, index=True, nullable=False)
    clicks = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)

class Click(Base):
    __tablename__ = 'clicks'
    id = Column(Integer, primary_key=True, index=True)
    url_id = Column(Integer, ForeignKey('urls.id'))
    clicked_at = Column(DateTime, default=datetime.utcnow)
    url = relationship('Url', back_populates='clicks')

Url.clicks = relationship('Click', order_by=Click.clicked_at, back_populates='url')