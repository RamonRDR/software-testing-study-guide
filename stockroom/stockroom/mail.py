"""Send a message by e-mail. The lessons never call a real server."""
import os
import smtplib
from email.message import EmailMessage


def send_mail(recipient, subject, text):
    """Send the text through the server named in STOCKROOM_MAIL_HOST."""
    host = os.environ.get("STOCKROOM_MAIL_HOST")
    if not host:
        raise RuntimeError("set STOCKROOM_MAIL_HOST to send mail")
    message = EmailMessage()
    message["From"] = "stockroom@example.com"
    message["To"] = recipient
    message["Subject"] = subject
    message.set_content(text)
    with smtplib.SMTP(host, timeout=10) as server:
        server.send_message(message)
