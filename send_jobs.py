import requests

TOKEN = " "
CHAT_ID = " " 


message = """
🚀 New Job Found

Role: Data Analyst
Company: ABC
"""

url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

payload = {
    "chat_id": CHAT_ID,
    "text": message
}

requests.post(url, data=payload)

print("✅ Message sent")