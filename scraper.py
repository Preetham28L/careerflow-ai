import requests
from bs4 import BeautifulSoup
import pandas as pd

# URL
url = "https://remoteok.com/"

# Headers
headers = {
    "User-Agent": "Mozilla/5.0"
}

# Request website
response = requests.get(url, headers=headers)

print("Status Code:", response.status_code)

# Parse HTML
soup = BeautifulSoup(response.text, "html.parser")

# Find all jobs
jobs = soup.select("tr.job")

print("Jobs Found:", len(jobs))

# Store jobs
job_list = []

# Keywords
keywords = ["data", "python", "analyst", "ai"]

# Loop through jobs
for job in jobs:

    # Extract title
    title_tag = job.select_one("h2")

    # Extract company
    company_tag = job.select_one("h3")

    # Skip if missing
    if not title_tag or not company_tag:
        continue

    title = title_tag.text.strip()
    company = company_tag.text.strip()

    print(title, "-", company)

    # Filter relevant jobs
    if any(word in title.lower() for word in keywords):

        print("✅ Relevant Job Found")

        job_list.append({
            "Title": title,
            "Company": company
        })

# Save jobs
if len(job_list) > 0:

    df = pd.DataFrame(job_list)

    df.to_csv("jobs.csv", index=False)

    print("✅ Jobs saved successfully")

else:
    print("❌ No matching jobs found")