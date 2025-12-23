import smtplib
from email.message import EmailMessage
from config import EMAIL_ADDRESS, EMAIL_PASSWORD

def send_otp(email, otp):
    message = EmailMessage()
    message["Subject"] = "Password Reset OTP"
    message["From"] = EMAIL_ADDRESS
    message["To"] = email
    message.set_content(f"Your OTP is {otp}. It is valid for 5 minutes.")

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
        server.send_message(message)
