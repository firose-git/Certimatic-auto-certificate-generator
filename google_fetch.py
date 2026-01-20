
import json
import os
import gspread
from dotenv import load_dotenv
from oauth2client.service_account import ServiceAccountCredentials

# Load environment variables
load_dotenv()

# Google API scope
scope = [
    'https://spreadsheets.google.com/feeds',
    'https://www.googleapis.com/auth/drive'
]

# Read from .env
SERVICE_ACCOUNT_FILE = os.getenv("GOOGLE_SERVICE_ACCOUNT_JSON")
SHEET_URL = os.getenv("GOOGLE_SHEET_URL")
PROCESSED_FILE = 'processed_ids.json'

# Authorize
creds = ServiceAccountCredentials.from_json_keyfile_name(
    SERVICE_ACCOUNT_FILE,
    scope
)
client = gspread.authorize(creds)

# Open sheet
sheet = client.open_by_url(SHEET_URL).sheet1




def fetch_new_entries():
    rows = sheet.get_all_records()
    try:
        with open(PROCESSED_FILE, 'r') as f:
            done = set(json.load(f))
    except FileNotFoundError:
        done = set()
    new = []
    for row in rows:
        rid = row.get('Timestamp')
        if rid and rid not in done:
            new.append(row)
            done.add(rid)
    with open(PROCESSED_FILE, 'w') as f:
        json.dump(list(done), f)
    return new
