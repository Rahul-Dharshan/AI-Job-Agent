from scrapers.greenhouse import get_jobs
from utils.filter import filter_jobs
from config import COMPANIES
from utils.job_db import save_jobs

all_jobs = []

for company in COMPANIES:
    print(f"Searching {company}...")

    jobs = get_jobs(company)
    all_jobs.extend(jobs)

filtered_jobs = filter_jobs(all_jobs)

print(f"\nTotal Jobs Collected: {len(all_jobs)}")
print(f"Matching Jobs: {len(filtered_jobs)}")

for job in filtered_jobs[:20]:
    print(job)

count = save_jobs(filtered_jobs)

print(f"\n✅ Saved {count} new jobs to the database.")