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

## 🔄 Automatic Email Sending – Service Account, Google Sheets & IoT Workshop Setup

This section explains how to **clone the project**, configure the **Google Service Account**, connect **Google Sheets**, and run the server so that **IoT Workshop certificates are sent automatically while the program is running**.

---

### Clone the Repository

Open terminal and run:

```bash
git clone https://github.com/firose-git/Certimatic-auto-certificate-generator.git
cd Certimatic-auto-certificate-generator


---

### 1️⃣ Create a Google Service Account (Required for Automation)

1. Go to **Google Cloud Console** → https://console.cloud.google.com  
2. Create a **New Project** (or select an existing one)
3. Navigate to **IAM & Admin → Service Accounts**
4. Click **Create Service Account**
   - Service account name: `certimatic-bot`
   - Role: **Editor** (or Sheets access)
5. Click **Done**

---

### 2️⃣ Generate Service Account Key (JSON)

1. Open the created service account
2. Go to **Keys → Add Key → Create new key**
3. Select **JSON**
4. Download the file and rename it as:

service_account.json


5. Place this file inside your **project root folder**

📌 Inside this file, copy the value of:
```json
"client_email": "xxxx@xxxx.iam.gserviceaccount.com"

3️⃣ Create Google Sheet & Share with Service Account

Create a Google Form

Link it to a Google Sheet (Responses sheet)

Open the Google Sheet → Click Share

Paste the copied client_email from service_account.json

Give Editor access

Save

✅ This step is mandatory — without sharing, automation will NOT work.

4️⃣ Configure .env File

Create a .env file in your project root:

FLASK_APP=certimatic.py
FLASK_ENV=development
SECRET_KEY=your_secrets_keys
EMAIL_DEFAULT_NAME=your_default_sender_name
GOOGLE_SERVICE_ACCOUNT_JSON=service_account.json
GOOGLE_SHEET_URL=https://docs.google.com/spreadsheets/d/YOUR_SHEET_ID/edit
MAIL_USERNAME=your_email@gmail.com
MAIL_PASSWORD=your_gmail_app_password


📌 Use Gmail App Password, not your normal password.

5️⃣ Run the Server (Automation Starts)

In terminal:

python certimatic.py


✅ What happens next:

Server starts running

Continuously checks Google Sheet

Detects new entries

Generates certificate automatically

Sends certificate to participant email

No manual trigger needed.

6️⃣ Stop the Server (When Work Is Complete)

When you want to stop automation:

CTRL + C


This safely stops the process.

✅ Final Flow Summary
Google Form Submission
        ↓
Google Sheet (Shared with Service Account)
        ↓
CertiMatic Server (Running in Terminal)
        ↓
Certificate Generated
        ↓
Email Sent Automatically


📌 Important Notes

Server must remain running for automation

Service account email must be shared with the sheet

.env and service_account.json should never be pushed to GitHub

----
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

