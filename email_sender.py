import smtplib
from email.mime.text import MIMEText
from config import EMAIL_USER, EMAIL_PASS, EMAIL_TO


def send_email(subject, body):
    msg = MIMEText(body, "plain", "utf-8")
    msg["Subject"] = subject
    msg["From"] = EMAIL_USER
    msg["To"] = EMAIL_TO

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(EMAIL_USER, EMAIL_PASS)
        server.sendmail(EMAIL_USER, EMAIL_TO, msg.as_string())
        server.quit()
        print("Email envoyé ✅")
    except Exception as e:
        print("Erreur envoi email:", e)
