# URL Shortener

A simple URL shortener built with FastAPI, SQLAlchemy, PostgreSQL, and a small HTML frontend.

The application accepts an original URL, generates a random six-character short code, stores the mapping in PostgreSQL, and redirects visitors when they open the short code.

## Features

- Web interface for creating short URLs
- REST API for creating URL mappings
- Random six-character short codes
- Duplicate URL detection
- PostgreSQL persistence
- Automatic redirect from a short code to the original URL
- Interactive API documentation at `/docs`

## Project Structure

```text
url_shortner/
├── main.py          # FastAPI routes and short-code generation
├── database.py      # PostgreSQL engine and database session
├── models.py        # SQLAlchemy URL model
├── schemas.py       # Pydantic request/response schemas
├── templates/
│   └── index.html   # Web interface
└── README.md
```

## Requirements

- Python 3.9 or newer
- A PostgreSQL database
- The following Python packages:
  - `fastapi`
  - `uvicorn`
  - `sqlalchemy`
  - `psycopg2-binary`
  - `python-dotenv`
  - `jinja2`

## Installation

1. Open a terminal in the `url_shortner` directory:

   ```bash
   cd url_shortner
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   ```

   On Windows:

   ```bash
   .venv\Scripts\activate
   ```

   On macOS or Linux:

   ```bash
   source .venv/bin/activate
   ```

3. Install the dependencies:

   ```bash
   pip install fastapi uvicorn sqlalchemy psycopg2-binary python-dotenv jinja2
   ```

## Database Configuration

Create a `.env` file in the `url_shortner` directory:

```env
user=your_postgres_user
password=your_postgres_password
host=your_postgres_host
port=5432
dbname=your_database_name
```

The database URL is created in `database.py` using these values:

```text
postgresql+psycopg2://user:password@host:port/dbname?sslmode=require
```

The application uses `sslmode=require`, so the PostgreSQL server must support SSL. If your local database does not use SSL, update the `DATABASE_URL` in `database.py`.

The `urls` table is created automatically when `main.py` starts.

## Running the Application

From the `url_shortner` directory, run:

```bash
uvicorn main:app --reload
```

Open:

- Web interface: `http://127.0.0.1:8000`
- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## Using the Web Interface

1. Open `http://127.0.0.1:8000`.
2. Enter an original URL, such as `https://example.com`.
3. Select **Create short URL**.
4. The generated short code is shown in the result area.

The short code can be opened at:

```text
http://127.0.0.1:8000/<short_code>
```

For example, if the generated code is `Ab12Cd`, visit:

```text
http://127.0.0.1:8000/Ab12Cd
```

The application redirects to the stored original URL.

## API

### Create a Short URL

```http
POST /urls/
Content-Type: application/json
```

Request body:

```json
{
  "original_url": "https://example.com"
}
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

Example with `curl`:

```bash
curl -X POST "http://127.0.0.1:8000/urls/" \
  -H "Content-Type: application/json" \
  -d "{\"original_url\":\"https://example.com\"}"
```

If the original URL already exists, the API returns HTTP `400` with a message containing the existing short code.

### Redirect to the Original URL

```http
GET /{short_url}
```

Example:

```bash
curl -I "http://127.0.0.1:8000/Ab12Cd"
```

If the short code does not exist, the API returns HTTP `404`.

## Notes

- Short codes are generated using a random selection of letters and digits.
- The application checks the database before using a generated code to avoid collisions.
- The `click_count` field exists in the database schema but is not currently incremented by the redirect endpoint.
- Keep `.env` out of source control because it contains database credentials.
