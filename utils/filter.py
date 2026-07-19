KEYWORDS = [
    "aws data engineer",
    "data engineer",
    "cloud engineer",
    "devops engineer",
    "platform engineer",
    "data analyst",
]

def filter_jobs(jobs):
    filtered = []

    for job in jobs:
        title = job["title"].lower()

        if any(keyword in title for keyword in KEYWORDS):
            filtered.append(job)

    return filtered