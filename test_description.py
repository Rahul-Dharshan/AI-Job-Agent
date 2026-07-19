from scrapers.greenhouse import get_job_description

url = "https://stripe.com/jobs/search?gh_jid=7548037"

description = get_job_description(url)

print("Length:", len(description))
print()
print(description[:1000])