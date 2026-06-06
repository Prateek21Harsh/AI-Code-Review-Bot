# AI Code Review Bot

REST API that accepts code diffs and uses Google Gemini to provide intelligent review comments.

**Stack:** FastAPI + Gemini API + Docker

## Prerequisites

- Python 3.12+
- A [Google Gemini API key](https://aistudio.google.com/app/apikey)

## Setup

```bash
# Clone the repo
git clone <repo-url> && cd AI_code_review_bot

# Create .env from the example
cp .env.example .env
```

Edit `.env` and set your Gemini API key:

```
GEMINI_API_KEY=your-actual-api-key
```

## Run Locally

```bash
# Install dependencies
pip install -r requirements.txt

# Start the server
uvicorn app.main:app --reload --port 8000
```

The API is now available at http://localhost:8000

## Run with Docker Desktop

```bash
# Build and start the container
docker compose up --build
```

To run in detached mode:

```bash
docker compose up --build -d
```

To stop:

```bash
docker compose down
```

The API is available at http://localhost:8000

## API Endpoints

### Health Check

```
GET /health
```

### Code Review

```
POST /review
Content-Type: application/json
```

**Request body:**

```json
{
  "diff": "--- a/main.py\n+++ b/main.py\n@@ -1,3 +1,4 @@\n+import os\n import sys\n",
  "language": "python",
  "context": "This is a CLI utility"
}
```

**Response:**

```json
{
  "comments": [
    {
      "line": 1,
      "suggestion": "Consider using `from os import environ` if you only need env vars.",
      "severity": "info"
    }
  ],
  "summary": "Overall the diff looks clean. One minor suggestion."
}
```

## Interactive Docs

Visit http://localhost:8000/docs for the Swagger UI.
