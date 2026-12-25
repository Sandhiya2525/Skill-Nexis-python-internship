
# Skill Nexis - Week 4
# Task 3: Email Automation using smtplib

import smtplib
from email.message import EmailMessage
from getpass import getpass

# Email details
sender_email = input("Enter your email address: ")
app_password = getpass("Enter your email app password: ")

receiver_email = input("Enter receiver email address: ")

subject = input("Enter email subject: ")
body = input("Enter email message: ")

# Create email message
message = EmailMessage()
message["From"] = sender_email
message["To"] = receiver_email
message["Subject"] = subject
message.set_content(body)

# Connect to Gmail SMTP server
try:
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(sender_email, app_password)
        server.send_message(message)

    print("Email sent successfully!")

except Exception as e:
    print("Email sending failed:", e)
