from groq import Groq
import pandas as pd

# Groq client
client = Groq(
    api_key="  "
)

# Read CSV
df = pd.read_csv("jobs.csv")

# Your skills
your_skills = [
    "Python",
    "SQL",
    "Machine Learning",
    "Data Analysis"
]

# Analyze jobs
for index, row in df.head(3).iterrows():

    title = row["Title"]
    company = row["Company"]

    prompt = f"""
    Candidate Skills:
    {your_skills}

    Job Role:
    {title}

    Company:
    {company}

    Give:
    - Match Score
    - Matching Skills
    - Missing Skills
    """

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    print("\n")
    print("=" * 50)
    print("JOB:", title)
    print(response.choices[0].message.content)