import requests
import json
import os
from dotenv import load_dotenv

# Load API key
load_dotenv()

API_KEY = os.getenv("OPENWEATHER_API_KEY")

BASE_URL = "https://api.openweathermap.org/data/2.5/weather"


def get_weather():

    city = input("Enter city name: ").strip()

    if not city:
        print("Please enter a city name.")
        return

    if not API_KEY:
        print("API key not found. Check your .env file.")
        return

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(BASE_URL, params=params, timeout=10)

        if response.status_code == 404:
            print("City not found!")

        elif response.status_code == 401:
            print("Invalid API key or API key not activated.")

        else:
            response.raise_for_status()

            data = response.json()

            print("\n========== WEATHER REPORT ==========")
            print("City:", data["name"])
            print("Temperature:", data["main"]["temp"], "°C")
            print("Feels Like:", data["main"]["feels_like"], "°C")
            print("Humidity:", data["main"]["humidity"], "%")
            print("Weather:", data["weather"][0]["description"])
            print("Wind Speed:", data["wind"]["speed"], "m/s")
            print("===================================")

    except requests.exceptions.RequestException as e:
        print("Connection error:", e)


if __name__ == "__main__":
    get_weather()