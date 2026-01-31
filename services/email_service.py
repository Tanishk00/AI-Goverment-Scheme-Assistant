import smtplib
import os
from dotenv import load_dotenv

load_dotenv()

def send_payment_email(to_email, upi_id,amount):
    sender = os.getenv("SMTP_EMAIL")
    password = os.getenv("SMTP_PASSWORD")

    message = f"""
    Subject: Upgrade to Premium
    
    Please pay Rs.{amount} to the following UPI ID:

    UPI ID: {upi_id}

    Note: Premium Subscription

    """

    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    server.login(sender, password)
    server.sendmail(sender, to_email, message)
    server.quit()
