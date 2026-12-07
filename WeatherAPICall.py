import datetime as dt
import requests
import os
from dotenv import load_dotenv

#initial vars and defs

BASE_URL = "http://api.openweathermap.org/data/2.5/weather?"
CITY = "Adelaide, SA, Australia"

load_dotenv()
API_KEY = os.getenv("API_KEY")

def kelvin_to_celsius_fahrenheit(kelvin):
    celsius = kelvin - 273.15
    fahrenheit = celsius * (9/5) + 32
    return celsius, fahrenheit

url = BASE_URL + "appid=" + API_KEY + "&q=" + CITY

# getting information out the .json

response = requests.get(url).json()

temp_kelvin = response['main']['temp']
temp_celsius, temp_fahrenheit = kelvin_to_celsius_fahrenheit(temp_kelvin)

feels_like_kelvin = response['main']['feels_like']
feels_like_celsius, feels_like_fahrenheit = kelvin_to_celsius_fahrenheit(feels_like_kelvin) 

humidity = response['main']['humidity']

wind_speed = response['wind']['speed']

description = response['weather'][0]['description']

local_tz = dt.timezone(dt.timedelta(seconds=response['timezone']))

sunrise_time = dt.datetime.fromtimestamp(response['sys']['sunrise'], tz=local_tz)
sunset_time = dt.datetime.fromtimestamp(response['sys']['sunset'], tz=local_tz)

formatted_sunrise = sunrise_time.strftime("%I:%M %p")
formatted_sunset = sunset_time.strftime("%I:%M %p")

# printing out weather report:

print(f"Weather Report in {CITY}")
print()
print(f"General Description: {description}")
print()
print(f"Temperature: {temp_celsius:.2f} C°")
print(f"Temperature feels like: {feels_like_celsius:.2f} C°")
print(f"Humidity: {humidity:.0f}%")
print(f"Wind Speed: {wind_speed:.1f} m/s")
print(f"Sunrise Local Time: {formatted_sunrise}")
print(f"Sunset Local Time: {formatted_sunset}")