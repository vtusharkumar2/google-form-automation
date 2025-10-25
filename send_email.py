import smtplib
from email.message import EmailMessage
import os

EMAIL_ADDRESS = os.getenv("vtusharkumar2@gmail.com") or "vtusharkumar2@gmail.com"
EMAIL_PASSWORD = os.getenv("hdfaqpeeeziocoew") or "hdfaqpeeeziocoew"  # no spaces

TO_EMAIL = "tech@themedius.ai"
CC_EMAIL = "hr@themedius.ai"

msg = EmailMessage()
msg["From"] = EMAIL_ADDRESS
msg["To"] = TO_EMAIL
msg["Cc"] = CC_EMAIL
msg["Subject"] = "Python (Selenium) Assignment - Tushar Kumar"
msg.set_content("Dear Team,\n\nPlease find attached my assignment.\n\nBest regards,\nTushar Kumar")

# Attach files
for filename in ["confirmation.png", "resume.pdf"]:
    if os.path.exists(filename):
        with open(filename, "rb") as f:
            msg.add_attachment(f.read(), maintype="application", subtype="octet-stream", filename=filename)
        print(f"✅ Attached: {filename}")
    else:
        print(f"⚠️ File not found: {filename}")

# Send via SSL
try:
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:  # <-- SSL port
        smtp.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
        smtp.send_message(msg)
        print("✅ Email sent successfully!")
except Exception as e:
    print("❌ Error sending email:", e)