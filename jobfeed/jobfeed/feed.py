"""Tiny job feed for freshers. Read, clean, and search job posts."""
import json
import re
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

CITY_ALIASES = {
    "bangalore": "Bengaluru",
    "gurgaon": "Gurugram",
    "delhi": "New Delhi",
    "navi mumbai": "Mumbai",
}


def load(path="data/jobs.json"):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def normalize_city(city):
    c = str(city or "").strip()
    if not c:
        return ""
    return CITY_ALIASES.get(c.casefold(), c.title())


def min_years(experience):
    e = str(experience or "").lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return int(nums[0]) if nums else None


def is_fresher(job):
    y = min_years(job.get("experience", ""))
    return y is not None and y <= 1


def _clean_url(url):
    if not url:
        return ""
    parts = urlsplit(str(url).strip())
    tracking_names = {
        "fbclid", "gclid", "dclid", "msclkid", "ref",
        "referrer", "source", "campaignid", "trackingid",
    }
    query = [
        (key, value)
        for key, value in parse_qsl(parts.query, keep_blank_values=True)
        if not key.casefold().startswith("utm_")
        and key.casefold() not in tracking_names
    ]
    return urlunsplit((
        parts.scheme.casefold(),
        parts.netloc.casefold(),
        parts.path.rstrip("/"),
        urlencode(sorted(query)),
        "",
    ))


def dedupe(jobs):
    seen, out = set(), []
    for job in jobs:
        key = (
            str(job.get("company", "")).strip().casefold(),
            str(job.get("title", "")).strip().casefold(),
            normalize_city(job.get("city", "")).casefold(),
            _clean_url(job.get("url", "")),
        )
        if key not in seen:
            seen.add(key)
            out.append(job)
    return out


def fresher_feed(jobs):
    return [
        dict(job, city=normalize_city(job.get("city", "")))
        for job in dedupe(jobs)
        if is_fresher(job)
    ]


def search(jobs, city=None, role_contains=None, fresher_only=True):
    results = fresher_feed(jobs) if fresher_only else [
        dict(job, city=normalize_city(job.get("city", "")))
        for job in dedupe(jobs)
    ]

    if city:
        wanted_city = normalize_city(city).casefold()
        results = [
            job for job in results
            if job.get("city", "").casefold() == wanted_city
        ]

    if role_contains:
        term = str(role_contains).strip().casefold()
        results = [
            job for job in results
            if term in str(job.get("title", "")).casefold()
        ]

    return sorted(
        results,
        key=lambda job: str(job.get("posted_on", "")),
        reverse=True,
    )
