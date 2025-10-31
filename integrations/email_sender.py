# integrations/email_sender.py
import smtplib, os
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import config

def send_email_html(subject, html_body, recipients):
    msg = MIMEMultipart('alternative')
    msg['Subject'] = subject
    msg['From'] = f"{config.SENDER_NAME} <{config.GMAIL_SENDER}>"
    msg['To'] = ', '.join(recipients or [config.GMAIL_SENDER])
    part = MIMEText(html_body, 'html')
    msg.attach(part)
    server = smtplib.SMTP(config.SMTP_SERVER, config.SMTP_PORT)
    server.starttls()
    server.login(os.getenv('SMTP_USER') or config.SMTP_USER, os.getenv('SMTP_PASSWORD') or config.SMTP_PASSWORD)
    server.sendmail(config.SMTP_USER, recipients or [config.GMAIL_SENDER], msg.as_string())
    server.quit()
