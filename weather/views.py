from django.shortcuts import render
from django.http import JsonResponse
import requests
from datetime import datetime
import pickle
import numpy as np
import os

# Load the ML model (from project root)
MODEL_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "crop_model.pkl")
crop_model = pickle.load(open(MODEL_PATH, "rb"))

# Home page
def home(request):
    recommended_crops = None

    if request.method == "POST":
        try:
            # Get soil and location inputs
            N = float(request.POST.get("N", 0))
            P = float(request.POST.get("P", 0))
            K = float(request.POST.get("K", 0))
            ph = float(request.POST.get("ph", 7))
            location = request.POST.get("location", "Delhi")

            # Fetch weather data
            temperature, humidity, rainfall = fetch_weather_data(location)

            # Predict crops using ML model
            recommended_crops = recommend_crop_ml(N, P, K, ph, temperature, humidity, rainfall)

        except Exception as e:
            print("Error in recommendation:", e)
            recommended_crops = ["Error computing crops. Please try again"]

    return render(request, 'weather/home.html', {'recommended_crops': recommended_crops})

# Fetch weather by location (for ML recommendation)
def fetch_weather_data(location):
    API_KEY = "bda81b00fe284efbd2b0fcb3a1e5cc30"  # Replace with your OpenWeatherMap API key
    try:
        url = f"http://api.openweathermap.org/data/2.5/weather?q={location}&appid={API_KEY}&units=metric"
        response = requests.get(url).json()
        temp = response['main']['temp']
        humidity = response['main']['humidity']
        rainfall = response.get('rain', {}).get('1h', 0)  # rain in mm
        return temp, humidity, rainfall
    except Exception as e:
        print("Error fetching weather:", e)
        return 25.0, 50.0, 0  # default values if API fails

# ML-based crop recommendation
def recommend_crop_ml(N, P, K, ph, temp, humidity, rainfall):
    features = np.array([[N, P, K, temp, humidity, ph, rainfall]])
    crop = crop_model.predict(features)
    return [crop[0]]  # return as list for template

# Fetch weather (for front-end display using GPS coordinates)
def fetch_weather(request):
    lat = request.GET.get('lat', None)
    lon = request.GET.get('lon', None)
    API_KEY = "bda81b00fe284efbd2b0fcb3a1e5cc30"

    if lat and lon:
        try:
            url = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={API_KEY}&units=metric"
            response = requests.get(url)
            data = response.json()
            if response.status_code == 200:
                weather = {
                    'city': data.get('name'),
                    'temperature': data['main']['temp'],
                    'feels_like': data['main']['feels_like'],
                    'humidity': data['main']['humidity'],
                    'pressure': data['main']['pressure'],
                    'weather': data['weather'][0]['description'].title(),
                    'wind_speed': data['wind']['speed'],
                    'icon': data['weather'][0]['icon'],
                    'sunrise': datetime.fromtimestamp(data['sys']['sunrise']).strftime('%H:%M'),
                    'sunset': datetime.fromtimestamp(data['sys']['sunset']).strftime('%H:%M'),
                }
            else:
                weather = None
        except Exception as e:
            print("Error:", e)
            weather = None
    else:
        weather = None

    return JsonResponse({'weather': weather})

# Optional: Old rule-based crop recommendation (fallback if ML fails)
def recommend_crop(N, P, K, ph, temp, humidity, rainfall):
    crops = []
    if N > 50 and P > 30 and K > 40 and 6 <= ph <= 7 and 20 <= temp <= 35:
        crops = ["Wheat", "Barley"]
    elif N > 40 and P > 20 and K > 30:
        crops = ["Rice", "Maize"]
    else:
        crops = ["Millets", "Legumes"]
    return crops
