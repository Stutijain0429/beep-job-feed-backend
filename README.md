# Beep Job Feed — Backend Track

A small fresher-focused job feed with a Python search function and FastAPI HTTP API.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
```

## Run tests

```bash
pytest -q
```

## Run the API

```bash
uvicorn app:app --reload
```

Then visit `http://127.0.0.1:8000/jobs`, or filter with
`http://127.0.0.1:8000/jobs?city=Pune&q=analyst`.
Interactive API documentation is available at `/docs`.

The API returns fresher-eligible jobs sorted by `posted_on` newest first.
