# 🎓 CentriMatic – Smart Certificate Automation

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![Flask](https://img.shields.io/badge/Flask-Flask-black)
![Google Sheets](https://img.shields.io/badge/Google%20Sheets-API-success)
![Automation](https://img.shields.io/badge/Automation-Enabled-brightgreen)
![Status](https://img.shields.io/badge/Status-Production%20Ready-success)

> **CentriMatic** is a lightweight, fully automated certificate generation system that monitors Google Form responses, generates personalized certificates, and emails them instantly — **no manual intervention required**.

---

## 🚀 What is CentriMatic?

CentriMatic is built for:
- 🎓 Colleges & Universities  
- 🏫 Training Institutes  
- 🧑‍💼 Workshops & Webinars  
- 🏆 Events & Hackathons  

**Flow:**
1. Reads new entries from Google Sheets  
2. Generates certificates using a template  
3. Sends certificates automatically via email  

Runs continuously in the background.

---
## 🚀 Project Preview

![CentriMatic Landing Page](assets/Landing.png)

---

## ✨ Features

✅ Automated certificate generation  
✅ Google Sheets–based tracking  
✅ Dynamic name rendering  
✅ Instant email delivery (PNG/PDF)  
✅ Background polling engine  
✅ Handles 100+ concurrent entries  
✅ Secure Gmail SMTP (App Password)  

---

## 🧠 Architecture

```text
Google Form → Google Sheet → CentriMatic Engine → Certificate → Email


🛠️ Tech Stack

| Layer      | Technology             |
| ---------- | ---------------------- |
| Language   | Python 3.9+            |
| Backend    | Flask                  |
| Automation | Background Thread      |
| API        | Google Sheets API      |
| Email      | Flask-Mail (SMTP)      |
| Template   | PNG Certificate        |
| Auth       | Google Service Account |

📁 Project Structure

CertiMatic/
├── __pycache__/
├── certificates/
├── fonts/
├── static/
├── templates/
├── .env
├── .gitignore
├── certimatic.py
├── generator.py
├── google_fetch.py
├── processed_emails.txt
├── processed_ids.json
├── README.md
├── requirements.txt
├── service_account.json
└── venv/


⚙️ Setup (Quick)

Add certificate template to static/

Create Google Service Account & enable Sheets API

Share Sheet with service account email

Set environment variables:

MAIL_USERNAME=you@gmail.com
MAIL_PASSWORD=GMAIL_APP_PASSWORD


Install dependencies:

pip install -r requirements.txt


Run:

python certimatic.py


✅ Server starts polling automatically.

📩 Email Config

Uses Flask-Mail

Gmail SMTP with App Password

Default sender:

email_default_name = "CentriMatic Certificate Service"

🤝 Contribution

Fork → Branch → Commit → Pull Request
Contributions are welcome.

🙌 Happy to Share

⭐ Star the repo
🍴 Fork and customize
📢 Share with your community

Happy to share. Happy to automate. 🚀

👨‍💻 Author

Mohamed Firose
mohamedfirose59@gmail.com

