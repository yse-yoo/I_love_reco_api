import requests
import os

OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")

def get_weather(city):
    if not OPENWEATHER_API_KEY:
        return None, None
    url = "http://api.openweathermap.org/data/2.5/weather"
    params = {"q": city, "appid": OPENWEATHER_API_KEY, "lang": "ja", "units": "metric"}
    data = requests.get(url, params=params).json()
    return data["weather"][0]["description"], data["main"]["temp"]
