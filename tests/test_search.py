from jobfeed.feed import search


def test_search_filters_city_and_role_and_sorts_newest_first():
    jobs = [
        {"company": "A", "title": "Data Analyst", "city": "pune", "experience": "0-2 yrs", "posted_on": "2026-01-01", "url": "https://example.com/a"},
        {"company": "B", "title": "Data Analyst Intern", "city": "PUNE", "experience": "Internship", "posted_on": "2026-02-01", "url": "https://example.com/b"},
        {"company": "C", "title": "Backend Engineer", "city": "Pune", "experience": "3-5 years", "posted_on": "2026-03-01", "url": "https://example.com/c"},
        {"company": "D", "title": "Data Analyst", "city": "Delhi", "experience": "Fresher", "posted_on": "2026-04-01", "url": "https://example.com/d"},
    ]

    result = search(jobs, city="PUNE", role_contains="analyst")

    assert [job["company"] for job in result] == ["B", "A"]


def test_search_can_include_non_fresher_jobs_when_requested():
    jobs = [
        {"company": "A", "title": "Backend Engineer", "city": "Pune", "experience": "5+ years", "posted_on": "2026-01-01", "url": "https://example.com/a"}
    ]
    assert len(search(jobs, fresher_only=False)) == 1
    assert search(jobs, fresher_only=True) == []
