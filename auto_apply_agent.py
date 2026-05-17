import pandas as pd
import requests
from groq import Groq


# CONFIG
BOT_TOKEN = " "
CHAT_ID = " "

client = Groq(
    api_key="  "
)

# YOUR PROFILE
your_skills = [
    "Python",
    "SQL",
    "Machine Learning",
    "Data Analysis"
]

your_name = "Preetham"

# LOAD JOBS
df = pd.read_csv("jobs.csv")

# LOOP JOBS
for _, row in df.iterrows():

    title = row["Title"]
    company = row["Company"]

   
    # AI ANALYSIS
   
    prompt = f"""
You are a job matching AI.

Candidate Skills:
{your_skills}

Job Title:
{title}

Company:
{company}

Return STRICT format:
MatchScore: <number 0-100>
MissingSkills: <comma separated>
"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}]
    )

    result = response.choices[0].message.content

  
    # EXTRACT SCORE
 
    try:
        score_line = [line for line in result.split("\n") if "MatchScore" in line][0]
        score = int(score_line.split(":")[1].strip())
    except:
        score = 0

    print(f"{title} → Score: {score}")

    # FILTER (AUTO APPLY CONDITION)
 
    if score >= 80:

        # GENERATE APPLICATION MESSAGE
 
        apply_prompt = f"""
Write a professional job application message.

Candidate: {your_name}
Job: {title}
Company: {company}

Keep it short (5-6 lines).
"""

        apply_response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": apply_prompt}]
        )

        message_text = apply_response.choices[0].message.content

     
        # TELEGRAM ALERT
     
        telegram_message = f"""
🚀 HIGH MATCH JOB (AUTO-APPLY READY)

💼 Role: {title}
🏢 Company: {company}
📊 Score: {score}

✉️ Suggested Application:
{message_text}
"""

        url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

        requests.post(url, data={
            "chat_id": CHAT_ID,
            "text": telegram_message
        })

        print(f"✅ Auto-Apply Ready: {title}")