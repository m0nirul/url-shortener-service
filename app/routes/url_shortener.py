from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.models import Url, Click
from app.database import get_db
from app.utils import generate_short_url
from datetime import datetime

router = APIRouter()

@router.post('/shorten')
async def shorten_url(original_url: str, db: Session = Depends(get_db)):
    short_url = generate_short_url(original_url)
    url = Url(original_url=original_url, short_url=short_url)
    db.add(url)
    db.commit()
    db.refresh(url)
    return {'short_url': short_url}

@router.get('/{short_url}')
async def redirect_to_url(short_url: str, db: Session = Depends(get_db)):
    url = db.query(Url).filter(Url.short_url == short_url).first()
    if not url:
        raise HTTPException(status_code=404, detail='URL not found')
    url.clicks += 1
    db.commit()
    db.refresh(url)
    click = Click(url_id=url.id, clicked_at=datetime.utcnow())
    db.add(click)
    db.commit()
    return {'original_url': url.original_url}

@router.get('/stats/{short_url}')
async def get_url_stats(short_url: str, db: Session = Depends(get_db)):
    url = db.query(Url).filter(Url.short_url == short_url).first()
    if not url:
        raise HTTPException(status_code=404, detail='URL not found')
    click_count = db.query(Click).filter(Click.url_id == url.id).count()
    return {'original_url': url.original_url, 'clicks': click_count}