import requests

url = "https://api.open-meteo.com/v1/forecast?latitude=48.85&longitude=2.35&current=temperature_2m,wind_speed_10m,relative_humidity_2m"

response = requests.get(url)
data = response.json()

current = data["current"]
print("Weather in Paris:")
print(f"Temperature: {current['temperature_2m']}°C")
print(f"Wind speed: {current['wind_speed_10m']} km/h")
print(f"Humidity: {current['relative_humidity_2m']}%")