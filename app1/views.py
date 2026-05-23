from django.shortcuts import render
import requests
from dotenv import load_dotenv
import os

load_dotenv()

def weather(request):
    weather_data = None
    error = None  
    api_key = os.getenv("API_KEY")
    if request.method == "POST":
        city = request.POST.get("city")

        url = "http://api.openweathermap.org/data/2.5/weather"
        params = {
            "q": city,
            "appid": api_key,
            "units": "metric"
        }

        response = requests.get(url, params=params)

        if response.status_code == 200:
            data = response.json()

            weather_data = {
                "city": data["name"],
                "temperature": data["main"]["temp"],
                "description": data["weather"][0]["description"],
                "icon": data["weather"][0]["icon"]
            }
        else:
            error = "City not found or API error"   

    return render(request, "app1/weather.html", {
        "weather_data": weather_data,
        "error": error
    })