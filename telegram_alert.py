import requests
import pandas as pd
from groq import Groq

# TELEGRAM CONFIG

BOT_TOKEN = " "
CHAT_ID = " "

# GROQ CONFIG
client = Groq(
    api_key=" "
)

# YOUR SKILLS

your_skills = [
    "Python",
    "SQL",
    "Machine Learning",
    "Data Analysis"
]


# READ JOBS CSV
try:
    df = pd.read_csv("jobs.csv")
except Exception as e:
    print("❌ Error reading jobs.csv:", e)
    exit()

if df.empty:
    print("❌ jobs.csv is empty")
    exit()

# LOOP JOBS

for index, row in df.iterrows():

    title = str(row.get("Title", "Unknown"))
    company = str(row.get("Company", "Unknown"))

    prompt = f"""
You are an AI Job Analyzer.

Candidate Skills:
{your_skills}

Job Role:
{title}

Company:
{company}

Return:
- Match Score (0-100)
- Matching Skills
- Missing Skills
Keep response short and structured.
"""

    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        ai_result = response.choices[0].message.content

    except Exception as e:
        print("❌ AI Error:", e)
        continue


    # TELEGRAM MESSAGE
    
    message = f"""
🚀 New Job Alert

💼 Role: {title}
🏢 Company: {company}

🤖 AI Analysis:
{ai_result}
"""

    try:
        url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

        payload = {
            "chat_id": CHAT_ID,
            "text": message,
            "parse_mode": "Markdown"
        }

        requests.post(url, data=payload)

        print(f"✅ Sent: {title}")

    except Exception as e:
        print("❌ Telegram Error:", e)