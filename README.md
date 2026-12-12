# Ai_search

Ai_search is a Flask backend that finds web documents or videos with DuckDuckGo, then sends the results to an AI API for topic-based arrangement.

## Table of Contents

- [Features](#features)
- [How It Works](#how-it-works)
- [Requirements](#requirements)
- [Installation](#installation)
- [Configuration](#configuration)
- [Running the Server](#running-the-server)
- [API](#api)
- [Project Structure](#project-structure)
- [Help Script](#help-script)
- [Contributing](#contributing)
- [Contact](#contact)

## Features

- Document search through DuckDuckGo text search
- Video search through DuckDuckGo video search
- AI processing of the returned URLs
- Optional search context fetched from the configured search API
- Flask blueprint-based API routing

## How It Works

The document and video endpoints accept a JSON search query, obtain up to 10 web results or 5 video results, and pass those URLs to `web_ai()`. The AI service combines the URLs with the user's topic and, when available, additional search context, then asks the configured AI API to arrange the results as JSON.

## Requirements

- Python 3
- An accessible DuckDuckGo search service
- A valid AI API endpoint
- The Python packages in `requirements.txt`

## Installation

```sh
git clone https://github.com/xbyit/Ai_search.git
cd Ai_search

python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

The dependencies are:

```text
Flask==3.0.0
requests==2.31.0
duckduckgo-search==2025.4.1
```

## Configuration

Application settings are in `config.py`:

```python
DEBUG = False
SEARCH_API_URL = "https://stract.com/beta/api/search"
AI_API_URL = "YOUR_AI_API_URL"
REQUEST_TIMEOUT = 30
```

- `SEARCH_API_URL` is used by `search_web()` to add external search context to AI prompts.
- `AI_API_URL` must be set to an endpoint that accepts the prompt as a `text` query parameter.
- `REQUEST_TIMEOUT` is the timeout, in seconds, for search and AI requests.
- `DEBUG` controls whether raw AI response text is included in JSON decoding errors.

Set `AI_API_URL` to a complete URL before starting the application.

## Running the Server

Start the Flask development server with:

```sh
python3 app.py
```

The server listens on `0.0.0.0:5000` and runs in debug mode when started directly through `app.py`.

## API

All endpoints accept JSON and are case-sensitive.

### Search Documents

```http
POST /api/search/document
Content-Type: application/json
```

Request:

```json
{
  "query": "example search term"
}
```

Success response:

```json
{
  "resulte": "AI processed response"
}
```

### Search Videos

```http
POST /api/search/video
Content-Type: application/json
```

Request:

```json
{
  "query": "example video search"
}
```

Success response:

```json
{
  "resulte": "AI processed response"
}
```

### Error Responses

- `400 {"error": "Query parameter is required."}` for a missing or empty `query`
- `404 {"error": "No URLs found."}` when DuckDuckGo returns no results
- `500 {"error": "Search request failed: ..."}`
- `500 {"error": "AI request failed: ..."}`
- `500 {"error": "AI response was not valid JSON", "raw_response": null}`

Example request:

```sh
curl -X POST http://127.0.0.1:5000/api/search/document \
  -H "Content-Type: application/json" \
  -d '{"query":"Flask API"}'
```

Route names are case-sensitive. `/api/search/document` is valid; `/api/search/Document` is not.

## Project Structure

```text
Ai_search/
├── app.py                  # Flask application and blueprint registration
├── config.py               # Search, AI, and timeout configuration
├── help.py                 # Command-line help topics
├── requirements.txt        # Python dependencies
├── Update.md               # Route caveats and update notes
├── routes/
│   └── api_routes.py       # Document and video API endpoints
└── services/
    ├── ai_service.py       # AI prompt, search context, and response parsing
    └── search_service.py   # DuckDuckGo web and video searches
```

## Help Script

Display command-line help topics with:

```sh
python3 help.py
python3 help.py --topic setup
python3 help.py --topic run
python3 help.py --topic about
```

## Contributing

Contributions are welcome. Open an issue or submit a pull request for bugs and improvements.

## Contact

- Telegram: https://t.me/XTOOLPYCHAT
