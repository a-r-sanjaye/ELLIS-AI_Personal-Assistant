import smtplib
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv

load_dotenv()

def send_email(to_email, subject, body):
    """
    Sends an email using SMTP.
    Requires EMAIL_USER and EMAIL_PASS environment variables.
    """
    sender_email = os.getenv("EMAIL_USER")
    sender_password = os.getenv("EMAIL_PASS")

    if not sender_email or not sender_password:
        return "Email credentials not found in environment variables. Please set EMAIL_USER and EMAIL_PASS."

    try:
        # Create the email
        message = MIMEMultipart()
        message["From"] = sender_email
        message["To"] = to_email
        message["Subject"] = subject
        message.attach(MIMEText(body, "plain"))

        # Connect to server and send
        # Defaulting to Gmail SMTP (change if needed)
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender_email, sender_password)
        server.send_message(message)
        server.quit()

        return f"Email successfully sent to {to_email}."
    except Exception as e:
        return f"Failed to send email: {str(e)}"
