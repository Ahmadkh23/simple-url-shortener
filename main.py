from fastapi import FastAPI, HTTPException, Depends
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
import validators
import redis

from database import SessionLocal, engine, Base
from models import URL
from utils import encode_base62

# -----------------------------
# INIT DB
# -----------------------------
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Distributed URL Shortener (No Jinja)")

# -----------------------------
# REDIS
# -----------------------------
cache = redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True
)

# -----------------------------
# DB SESSION
# -----------------------------
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# -----------------------------
# CREATE SHORT URL (API ONLY)
# -----------------------------
@app.post("/shorten")
def shorten_url(url: str, db: Session = Depends(get_db)):
    """
    Input: long URL
    Output: short URL (JSON)
    """

    # validate
    if not validators.url(url):
        raise HTTPException(status_code=400, detail="Invalid URL")

    # check DB
    existing = db.query(URL).filter(URL.original_url == url).first()
    if existing:
        return {
            "short_url": f"http://127.0.0.1:8000/{existing.short_code}"
        }

    # create DB entry
    new_url = URL(original_url=url, short_code="")
    db.add(new_url)
    db.commit()
    db.refresh(new_url)

    # generate code
    short_code = encode_base62(new_url.id)

    new_url.short_code = short_code
    db.commit()

    # cache it
    cache.set(short_code, url)

    return {
        "short_url": f"http://127.0.0.1:8000/{short_code}"
    }

# -----------------------------
# REDIRECT
# -----------------------------
@app.get("/{short_code}")
def redirect(short_code: str, db: Session = Depends(get_db)):

    # cache first
    cached = cache.get(short_code)
    if cached:
        return RedirectResponse(cached)

    # DB fallback
    url_entry = db.query(URL).filter(URL.short_code == short_code).first()

    if not url_entry:
        raise HTTPException(status_code=404, detail="URL not found")

    cache.set(short_code, url_entry.original_url)

    return RedirectResponse(url_entry.original_url)