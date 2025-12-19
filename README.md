# URL Shortener Service

A simple URL shortening service with API endpoints.

## Features
- URL shortening
- Click tracking
- REST API

## API Usage

### Shorten a URL

```http
POST /api/shorten
Content-Type: application/json

{
  "url": "https://example.com"
}
```

**Response**

```json
{
  "short_url": "http://short.ly/abc123"
}
```

### Get URL Clicks

```http
GET /api/clicks/{short_url}
```

**Response**

```json
{
  "clicks": 42
}
```
