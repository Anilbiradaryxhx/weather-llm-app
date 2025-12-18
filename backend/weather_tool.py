import requests
import os


OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")


def get_weather(city: str) -> str:
url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={OPENWEATHER_API_KEY}&units=metric"
response = requests.get(url).json()


if response.get("cod") != 200:
return "Could not fetch weather information."


temp = response['main']['temp']
desc = response['weather'][0]['description']
return f"It is {temp}°C with {desc} in {city}."