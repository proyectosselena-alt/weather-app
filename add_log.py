import sqlite3
from datetime import datetime

conn = sqlite3.connect("weather_log.db")
cursor = conn.cursor()

city = "Mareno di Piave"
temperature = 30
timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

cursor.execute("INSERT INTO logs (city, temperature, timestamp) VALUES (?, ?, ?)", (city, temperature, timestamp))

conn.commit()
conn.close()

print("Log saved!")