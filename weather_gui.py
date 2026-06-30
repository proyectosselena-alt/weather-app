import tkinter as tk
import requests

def get_weather():
    url = "https://api.open-meteo.com/v1/forecast?latitude=45.85&longitude=12.34&current=temperature_2m,apparent_temperature,wind_speed_10m,relative_humidity_2m"
    response = requests.get(url)
    data = response.json()
    temp = data["current"]["temperature_2m"]
    feels_like = data["current"]["apparent_temperature"]
    wind = data["current"]["wind_speed_10m"]
    humidity = data["current"]["relative_humidity_2m"]
    label.config(text=f"Temp: {temp}°C\nFeels like: {feels_like}°C\nWind: {wind} km/h\nHumidity: {humidity}%")

window = tk.Tk()
window.title("Weather App")
window.geometry("300x200")

label = tk.Label(window, text="Weather in Mareno di Piave", font=("Arial", 14))
label.pack(pady=20)

button = tk.Button(window, text="Get Weather", command=get_weather)
button.pack()

window.mainloop()