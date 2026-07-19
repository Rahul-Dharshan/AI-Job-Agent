from config import COMPANIES
from scrapers.greenhouse import get_jobs
from utils.filter import filter_jobs
from utils.job_db import save_jobs


def search_all_jobs():
    all_jobs = []

    for company in COMPANIES:
        try:
            jobs = get_jobs(company)
            all_jobs.extend(jobs)
        except Exception as e:
            print(f"Error searching {company}: {e}")

    filtered = filter_jobs(all_jobs)

    inserted = save_jobs(filtered)

    return {
        "total": len(all_jobs),
        "matched": len(filtered),
        "saved": inserted,
        "jobs": filtered
    }