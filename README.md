# URL Shortener Service

A simple URL shortening service with API endpoints. Provides a way to shorten long URLs and track click statistics.

## Installation

1. Clone the repository:
```bash
	git clone <repository_url>
	cd url-shortener-service
```
2. Create a virtual environment:
```bash
	python -m venv venv
	source venv/bin/activate
```
3. Install dependencies:
```bash
	pip install -r requirements.txt
```

## Usage

1. Run the application:
```bash
	python app.py
```
2. Use the API to shorten a URL:
```bash
	curl -X POST -d '{"long_url": "https://example.com"}' -H "Content-Type: application/json" http://127.0.0.1:5000/shorten
```
3. Access the shortened URL:
```bash
	http://127.0.0.1:5000/<short_code>
```
