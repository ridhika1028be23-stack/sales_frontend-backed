import smtplib
import os
from email.mime.text import MIMEText

def send_email(to_email, summary):

    sender = os.getenv("EMAIL_ADDRESS")
    password = os.getenv("EMAIL_PASSWORD")

    msg = MIMEText(summary)
    msg["Subject"] = "Your AI Sales Summary"
    msg["From"] = sender
    msg["To"] = to_email

    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    server.login(sender, password)

    server.send_message(msg)
    server.quit()