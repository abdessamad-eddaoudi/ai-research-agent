import os
import smtplib
from email.message import EmailMessage
from dotenv import load_dotenv

load_dotenv()

EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")

def send_email(report_path, recipient_email):

    msg = EmailMessage()

    msg["Subject"] = "Your AI Research Report"
    msg["From"] = EMAIL_ADDRESS
    msg["To"] = recipient_email

    msg.set_content(
         """
Hello,

Your AI-generated research report is attached.

This report was automatically generated using the AI Research Agent.

Best regards,
AI Research Agent
"""
    )

    # Attach the PDF
    with open(report_path, "rb") as f:
        file_data = f.read()
        file_name = os.path.basename(report_path)

    msg.add_attachment(
        file_data,
        maintype="application",
        subtype="pdf",
        filename=file_name
    )  

    # Send email
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
        smtp.send_message(msg)

    print(f"Report sent successfully to {recipient_email}")    