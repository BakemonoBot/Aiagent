import os 
import smtplib
from email.message import EmailMessage

from dotenv import load_dotenv

load_dotenv()

sender = os.environ["EMAIL_ADDRESS"]
password = os.environ["EMAIL_APP_PASSWORD"]

message = EmailMessage()
message["From"] = sender
message["To"] = sender
message["Subject"] = "Tes Email"
message.set_content("Halo, Kalau email ini masuk, pengiriman email berhasil.")

with smtplib.SMTP("smtp.gmail.com", 587) as server:
    server.starttls()
    server.login(sender, password)
    server.send_message(message)

print("Email berhasil dikirim ke", sender)