from flask import Flask, render_template
import threading
from flask_mail import Mail
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

# Configure Flask-Mail
app.config.update(
    MAIL_SERVER='smtp.gmail.com',
    MAIL_PORT=587,
    MAIL_USE_TLS=True,
    MAIL_USERNAME=os.getenv('MAIL_USERNAME'),
    MAIL_PASSWORD=os.getenv('MAIL_PASSWORD'),
    MAIL_DEFAULT_SENDER=os.getenv('EMAIL_DEFAULT_NAME')
)

mail = Mail(app)

# Now safe to import generator & set context
from generator import process_entries, set_mail_instance
from google_fetch import fetch_new_entries
import generator

set_mail_instance(mail)
generator.app = app  # Avoids circular import issue

@app.route('/')
def index():
    return render_template('index.html')

def background_worker():
    while True:
        entries = fetch_new_entries()
        if entries:
            process_entries(entries, app, mail)  # Make sure to pass app and mail
        threading.Event().wait(60)

if __name__ == '__main__':
    threading.Thread(target=background_worker, daemon=True).start()
    app.run(debug=True)
