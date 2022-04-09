from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uuid

app = FastAPI()

class UrlRequest(BaseModel):
    original_url: str

url_store = {}

@app.post("/shorten")
async def shorten_url(request: UrlRequest):
    short_id = str(uuid.uuid4())[:6]
    url_store[short_id] = request.original_url
    return {"short_url": f"http://localhost:8000/{short_id}"}
