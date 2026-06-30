import smtplib
from email.mime.text import MIMEText

sender = "proyectosselena@gmail.com"
receiver = "manradu77@yahoo.es"
app_password = "uduf ivsm xwwm lrsn"

message = MIMEText("Hello! This email was sent by Python!")
message["Subject"] = "My first Python email"
message["From"] = sender
message["To"] = receiver

with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
    server.login(sender, app_password)
    server.sendmail(sender, receiver, message.as_string())

print("Email sent successfully!")