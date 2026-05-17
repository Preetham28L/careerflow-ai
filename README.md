# 🚀 CareerFlow AI – Intelligent Job Workflow Agent

An AI-powered job automation system that scrapes job listings, analyzes them using LLMs, and sends personalized job alerts via Telegram.


## 📌 Features

- 🔍 Job scraping from remote job sites  
- 🧠 AI-powered job match scoring (Groq / LLM)  
- 📊 Skill-gap analysis (matching vs missing skills)  
- 📲 Telegram instant job alerts  
- 🧾 Auto job filtering based on score  
- 💾 Job storage using CSV / SQLite (upgrade-ready)  
- ⚙️ Modular workflow agent design  


## 🏗️ System Architecture

Job Source → Scraper → Data Store → AI Analyzer → Filter Engine → Telegram Alerts


## 🧰 Tech Stack

- Python 🐍  
- Pandas  
- BeautifulSoup / Requests  
- Groq LLM API  
- Telegram Bot API  


## 📂 Project Structure
careerflow-ai/
│
├── scraper.py # Scrapes job listings
├── analyzer.py # AI job analysis
├── telegram_alert.py # Sends Telegram alerts
├── jobs.csv # Stored job data
├── database.py # (optional) SQLite DB setup
├── auto_apply_agent.py # Advanced AI agent (Phase 5)
└── README.md


## 🔑 Setup API Keys
Groq API

Get your API key here:
https://console.groq.com


## Telegram Bot

Create your bot here:
https://t.me/BotFather


## How to Run
Step 1 — Scrape Jobs
python scraper.py
Step 2 — Analyze Jobs with AI
python analyzer.py
Step 3 — Send Telegram Alerts
python telegram_alert.py


## Disclaimer
This project is for educational and automation learning purposes.
Do not violate job platform terms while scraping or applying.