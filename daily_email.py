import requests
import smtplib
from email.mime.text import MIMEText

# Get weather
url = "https://api.open-meteo.com/v1/forecast?latitude=45.85&longitude=12.34&current=temperature_2m,apparent_temperature,wind_speed_10m,relative_humidity_2m"
response = requests.get(url)
data = response.json()
current = data["current"]

temp = current["temperature_2m"]
wind = current["wind_speed_10m"]
humidity = current["relative_humidity_2m"]
feels_like = current["apparent_temperature"]

# Build email
body = f"""Good morning Radu!

Today's weather in Bucharest:
Temperature: {temp}°C
Feels like: {feels_like}°C
Wind: {wind} km/h
Humidity: {humidity}%

Have a great day!
"""

sender = "proyectosselena@gmail.com"
receiver = "manradu77@yahoo.es"
app_password = "uduf ivsm xwwm lrsn"

message = MIMEText(body)
message["Subject"] = "☀️ Daily Weather - Bucharest"
message["From"] = sender
message["To"] = receiver

with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
    server.login(sender, app_password)
    server.sendmail(sender, receiver, message.as_string())

print("Weather email sent!")