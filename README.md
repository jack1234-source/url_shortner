# Shortly

> A clean, fast URL shortener powered by FastAPI.

Shortly turns long URLs into compact six-character links. It pairs a polished web interface with a small REST API, PostgreSQL persistence, and optional Redis caching for fast redirects.

![Status](https://img.shields.io/badge/status-active-success)
![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![FastAPI](https://img.shields.io/badge/built%20with-FastAPI-009688)

## Why Shortly?

- **One-click shortening** — paste a URL and receive a shareable short link.
- **Simple API** — create links with a JSON request.
- **Persistent storage** — mappings are saved in PostgreSQL.
- **Fast redirects** — Redis can cache frequently used mappings.
- **Duplicate awareness** — existing URLs return their current short code.
- **Interactive docs** — explore the API through Swagger UI or ReDoc.

## Product Preview

The frontend is a responsive, single-page interface with:

- A clear destination URL input
- Helpful loading and error states
- A copy-to-clipboard action
- Direct access to the generated short link
- Mobile-friendly layouts and reduced-motion support

## Tech Stack

| Layer | Technology |
| --- | --- |
| Web framework | FastAPI |
| Templates | Jinja2 |
| Database ORM | SQLAlchemy |
| Database | PostgreSQL |
| Cache | Redis |
| Validation | Pydantic |
| Server | Uvicorn |

## Project Layout

```text
url_shortner/
├── main.py             # Application routes and short-code generation
├── database.py         # PostgreSQL and Redis configuration
├── models.py           # SQLAlchemy URL model
├── schemas.py          # Pydantic request/response models
├── templates/
│   └── index.html      # Responsive web interface
├── requirements.txt    # Python dependencies
└── vercel.json         # Deployment configuration
```

## Getting Started

### 1. Set up Python

Python 3.9 or newer is recommended.

```bash
python -m venv .venv
source .venv/bin/activate
```

On Windows:

```powershell
.venv\Scripts\activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure your services

Create a `.env` file in the project root with your PostgreSQL and Redis settings:

```env
user=your_postgres_user
password=your_postgres_password
host=your_postgres_host
port=5432
dbname=your_database_name
REDIS_URL=redis://localhost:6379/0
```

> [!IMPORTANT]
> Keep `.env` out of source control. It contains credentials and local service configuration.

The database URL is assembled in `database.py` with `sslmode=require`. For a local PostgreSQL instance without SSL, update the connection string in that file.

### 4. Run the app

```bash
uvicorn main:app --reload
```

Then open:

- **Web interface:** `http://127.0.0.1:8000`
- **Swagger UI:** `http://127.0.0.1:8000/docs`
- **ReDoc:** `http://127.0.0.1:8000/redoc`

The `urls` table is created automatically when the application starts.

## Using the Interface

1. Visit the web interface.
2. Paste a complete URL, including `http://` or `https://`.
3. Select **Create short link**.
4. Copy the generated link or open it directly.

For example:

```text
http://127.0.0.1:8000/Ab12Cd
```

Opening that address redirects to the original destination.

## API Reference

### Create a short link

```http
POST /urls/
Content-Type: application/json
```

```json
{
  "original_url": "https://example.com"
}
```

Example:

```bash
curl -X POST "http://127.0.0.1:8000/urls/" \
  -H "Content-Type: application/json" \
  -d '{"original_url":"https://example.com"}'
```

Successful response:

```json
{
  "original_url": "https://example.com",
  "click_count": 0,
  "id": 1,
  "short_url": "Ab12Cd"
}
```

If the URL already exists, the API responds with HTTP `400` and the existing short code in the error detail.

### Follow a short link

```http
GET /{short_url}
```

The endpoint redirects to the original URL. An unknown code returns HTTP `404`.

## How It Works

```mermaid
flowchart LR
    A[User submits URL] --> B[FastAPI validates request]
    B --> C{URL already exists?}
    C -->|Yes| D[Return existing short code]
    C -->|No| E[Generate six-character code]
    E --> F[Save mapping in PostgreSQL]
    F --> G[Return short link]
    G --> H[Redirect visitor to original URL]
```
## Internal data flow (among databases)
```mermaid
flowchart LR
    A[user submits Short URL] --> B[FastAPI validates request]
    B --> C{URL checks Redis database (cache)}
    C -->|Yes| D[Returns original url(from redis)]
    C -->|No|  E{Checks the PostgreSQL}
    E -->|Yes| F[Sets data on redis and returns original url(from postgreSQL)]
    E -->|No| G[No data found in PostgreSQL]
```


Short codes use a random mix of uppercase letters, lowercase letters, and digits. The application checks PostgreSQL before accepting a generated code to avoid collisions.

## Notes

- The `click_count` field exists in the database model but is not incremented by the current redirect route.
- Redis is initialized from `REDIS_URL`; a valid Redis service is required by the current database module.
- Keep secrets and environment-specific values in `.env` and never commit that file.
