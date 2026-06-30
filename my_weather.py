import tkinter as tk
import requests
import sqlite3
from datetime import datetime

conn = sqlite3.connect("weather_log.db")
cursor = conn.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    city TEXT,
    temperature REAL,
    timestamp TEXT
)
""")
conn.commit()

def get_weather(lat, lon, city_name):
    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,apparent_temperature,wind_speed_10m,relative_humidity_2m"
    response = requests.get(url)
    data = response.json()
    temp = data["current"]["temperature_2m"]
    feels_like = data["current"]["apparent_temperature"]
    wind = data["current"]["wind_speed_10m"]
    humidity = data["current"]["relative_humidity_2m"]
    label.config(text=f"{city_name}\nTemp: {temp}°C\nFeels like: {feels_like}°C\nWind: {wind} km/h\nHumidity: {humidity}%")

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cursor.execute("INSERT INTO logs (city, temperature, timestamp) VALUES (?, ?, ?)", (city_name, temp, timestamp))
    conn.commit()

window = tk.Tk()
window.title("My Weather")
window.geometry("300x320")

label = tk.Label(window, text="Pick a city", font=("Arial", 14))
label.pack(pady=20)

btn1 = tk.Button(window, text="Mareno di Piave", command=lambda: get_weather(45.85, 12.34, "Mareno di Piave"))
btn1.pack(pady=5)

btn2 = tk.Button(window, text="Arad", command=lambda: get_weather(46.18, 21.32, "Arad"))
btn2.pack(pady=5)

btn3 = tk.Button(window, text="Curtea de Argeș", command=lambda: get_weather(45.13, 24.67, "Curtea de Argeș"))
btn3.pack(pady=5)

btn4 = tk.Button(window, text="Metz", command=lambda: get_weather(49.12, 6.18, "Metz"))
btn4.pack(pady=5)

window.mainloop()