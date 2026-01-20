from PIL import Image, ImageDraw, ImageFont
import os
from flask_mail import Message

# Set Flask-Mail instance globally
def set_mail_instance(mail_instance):
    global mail
    mail = mail_instance

# Generate certificate with centered name
def generate_certificate(name, filename, batch):
    # Select template based on batch
    if batch == "MCA - 2nd Sem":
        template_path = 'static/certificate_MCA.png' 
    elif batch == "BCA - 1st Sem":
        template_path = 'static/certificate_template.png' 
    elif batch == "BCA - 3rd Sem":
        template_path = 'static/certificate_BCA2.png' 
    else:
        print(f"⚠️ Unknown batch: {batch}. Skipping {name}.")
        return None  # or use a default template if you want

    base = Image.open(template_path)
    draw = ImageDraw.Draw(base)
    font = ImageFont.truetype('fonts/Symphony.ttf', size=115)

    bbox = draw.textbbox((0, 0), name, font=font)
    w, h = bbox[2] - bbox[0], bbox[3] - bbox[1]
    draw.text(((base.width - w) / 2, 500), name, fill='black', font=font)

    os.makedirs('certificates', exist_ok=True)
    path = os.path.join('certificates', filename)
    base.save(path)
    return path


def load_processed_emails(filename='processed_emails.txt'):
    if os.path.exists(filename):
        with open(filename, 'r') as f:
            return set(line.strip() for line in f)
    return set()

def save_processed_email(email, filename='processed_emails.txt'):
    with open(filename, 'a') as f:
        f.write(email + '\n')

# processed_emails = load_processed_emails()

def process_entries(entries, app, mail):
    processed_emails = load_processed_emails()

    for row in entries:
        name = row.get('1. Full Name \n\nPlease enter your correct full name. This name will be used on your certificate as it is. ')
        email = row.get('2. Email Address \n\n 🔐 Make sure your email is valid and active. Your certificate will be sent here. If the email is incorrect, you won’t receive your certificate.  ')
        batch = row.get('3. Choose your Batch ', '').strip()

        if not name or not email:
            continue

        if email in processed_emails:
            print(f"⚠️ Certificate already sent to: {email} — Skipping.")
            continue

        safe_filename = "".join(c for c in name if c.isalnum() or c in (' ', '_')).rstrip().replace(' ', '_')
        cert_file = generate_certificate(name, f"{safe_filename}.png", batch)

        if not cert_file:
            print(f"⚠️ Failed to generate certificate for {name} in batch {batch}.")
            continue
        print(f"✅ Processing entry for {name} in batch {batch}.")
        

        send_email(name, email, cert_file, app, mail)

        save_processed_email(email)
        processed_emails.add(email)  # ✅ Update in real-time



# Send certificate email with detailed message
def send_email(name, recipient, attachment_path, app, mail):
    with app.app_context():
        msg = Message(
            subject='🎓 AIMS Institutes - IoT Workshop Certificate',
            sender=app.config['MAIL_USERNAME'],
            recipients=[recipient]
        )
        msg.body = f"""
Dear {name},

🎓 Congratulations on successfully completing the *IoT Workshop* organized by **AIMS Institutes** – brought to you by the **Aurora Club**.

This initiative was guided and supported by:
Dean: Dr. Rekha Ma’am  
Faculty: Anusha Ma’am  

Your dedication and participation made this event a success.  
We’re thrilled to send your official certificate as an attachment to this email.

🌟 Organizing Team:
• Kiran Raj  
• Chandu  
• Mohamed Firose  
• Kishor  
• Vedant  

With appreciation and warm regards,  
**Team Aurora**  
*AIMS Institutes, Bengaluru*
"""

        with open(attachment_path, 'rb') as f:
            msg.attach(
                filename=os.path.basename(attachment_path),
                content_type='image/png',
                data=f.read()
            )

        mail.send(msg)
        print(f"✅ Certificate sent to {name} at {recipient}")
