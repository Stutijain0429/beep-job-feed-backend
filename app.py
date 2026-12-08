"""HTTP API for searching the job feed."""
from pathlib import Path

from fastapi import FastAPI, Query

from jobfeed.feed import load, search

app = FastAPI(title="Beep Job Feed API", version="1.0.0")
DATA_FILE = Path(__file__).parent / "data" / "jobs.json"


@app.get("/jobs")
def get_jobs(
    city: str | None = Query(default=None, description="Filter by city"),
    q: str | None = Query(default=None, description="Search text in job title"),
):
    """Return fresher jobs, optionally filtered by city and title."""
    return search(load(DATA_FILE), city=city, role_contains=q, fresher_only=True)


@app.get("/health")
def health():
    return {"status": "ok"}
