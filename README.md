# URL Shortener Service

A simple URL shortening service with API endpoints.

## Features
- URL shortening
- Click tracking
- REST API

## Installation

```bash
pip install -r requirements.txt
```

## Usage

### Shorten a URL

```bash
curl -X POST http://localhost:5000/shorten -d '{"url": "http://example.com"}' -H "Content-Type: application/json"
```

### Get a Shortened URL

```bash
curl http://localhost:5000/{short_code}
```

### Track Clicks

```bash
curl http://localhost:5000/track/{short_code}
```