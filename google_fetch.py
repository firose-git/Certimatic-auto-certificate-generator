import gspread
from oauth2client.service_account import ServiceAccountCredentials
import json

PROCESSED_FILE = 'processed_ids.json'

scope = ['https://spreadsheets.google.com/feeds','https://www.googleapis.com/auth/drive']
creds = ServiceAccountCredentials.from_json_keyfile_name('service_account.json', scope)
client = gspread.authorize(creds)
sheet = client.open_by_url('https://docs.google.com/spreadsheets/d/1SUBcGFVyxdOrdQV6NOF4M4gVMxSkYQzg_JarunAQZk8/edit?usp=sharing').sheet1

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
