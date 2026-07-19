import requests
from bs4 import BeautifulSoup


def get_jobs(company):
    url = f"https://boards-api.greenhouse.io/v1/boards/{company}/jobs"

    response = requests.get(url, timeout=15)

    if response.status_code != 200:
        return []

    data = response.json()

    jobs = []

    for job in data["jobs"]:
        jobs.append({
            "company": company,
            "title": job["title"],
            "location": job["location"]["name"],
            "url": job["absolute_url"]
        })

    return jobs


# ADD THIS NEW FUNCTION BELOW get_jobs()

def get_job_description(url):
    try:
        response = requests.get(
            url,
            headers={
                "User-Agent": "Mozilla/5.0"
            },
            timeout=20
        )

        soup = BeautifulSoup(response.text, "html.parser")

        return soup.get_text(" ", strip=True)

    except Exception as e:
        print(e)
        return ""