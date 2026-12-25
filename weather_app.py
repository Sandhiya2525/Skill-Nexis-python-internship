
# Skill Nexis - Week 4
# Task 4: Weather App using OpenWeather API

import urllib.request
import urllib.parse
import json

# Enter your API key here
API_KEY = "YOUR_API_KEY"

city = input("Enter city name: ")

# Prepare API URL
city_name = urllib.parse.quote(city)

url = (
    "https://api.openweathermap.org/data/2.5/weather"
    "?q=" + city_name +
    "&appid=" + API_KEY +
    "&units=metric"
)

try:
    # Fetch weather data
    response = urllib.request.urlopen(url)
    data = json.loads(response.read().decode())

    # Extract weather details
    temperature = data["main"]["temp"]
    humidity = data["main"]["humidity"]
    weather = data["weather"][0]["description"]
    wind_speed = data["wind"]["speed"]

    # Display results
    print("\n===== WEATHER REPORT =====")
    print("City:", city)
    print("Temperature:", temperature, "°C")
    print("Weather:", weather)
    print("Humidity:", humidity, "%")
    print("Wind Speed:", wind_speed, "m/s")

except Exception as e:
    print("Unable to fetch weather data.")
    print("Error:", e)
