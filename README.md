# Distributed URL Shortener

A simple URL shortener built with FastAPI, SQLite, and Redis caching. It converts long URLs into short codes and redirects users efficiently using cached lookups.

---

## Features

- Shorten long URLs into compact short codes
- Redirect short URLs to original URLs
- Redis caching for faster lookups
- SQLite database for persistence
- Base62 encoding for short code generation
- REST API (JSON-based)

---

## Tech Stack

- Python
- FastAPI
- SQLite (SQLAlchemy ORM)
- Redis
- Validators (URL validation)

---

## Project Structure

distributed-url-shortener/
├── main.py          # FastAPI application
├── database.py      # Database setup
├── models.py        # SQLAlchemy models
├── utils.py         # Base62 encoding logic

---

## Installation

### Clone repo
git clone <repo-url>
cd distributed-url-shortener

### Create virtual environment
python3 -m venv venv
source venv/bin/activate

### Install dependencies
pip install fastapi uvicorn sqlalchemy redis validators python-multipart

### Start Redis
brew services start redis
redis-cli ping

Expected:
PONG

---

## Run Server

uvicorn main:app --reload

Open:
http://127.0.0.1:8000

---

## API

### Shorten URL

POST /shorten?url=https://google.com

OR JSON version:

POST /shorten
Content-Type: application/json

{
  "url": "https://google.com"
}

Response:

{
  "short_url": "http://127.0.0.1:8000/a"
}

---

### Redirect

GET /{short_code}

Example:
http://127.0.0.1:8000/a

Redirects to original URL.

---

## How It Works

1. User submits long URL
2. Validate URL
3. Store in SQLite
4. Generate Base62 short code
5. Cache in Redis
6. Return short URL
7. Redirect checks Redis first, DB fallback

---

## Future Improvements

- URL expiration
- Click analytics
- Custom aliases
- Rate limiting
- Docker support
- Cloud deployment

---

## License

MIT
