from django.shortcuts import render
from django.http import JsonResponse
from .models import CropInfo
import requests
from datetime import datetime
import pickle
import numpy as np
import os

# Root folder
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Crop recommendation model files
MODEL_PATH = os.path.join(BASE_DIR, "crop_model.pkl")
SCALER_PATH = os.path.join(BASE_DIR, "scaler.pkl")
ENCODER_PATH = os.path.join(BASE_DIR, "label_encoder.pkl")

# Safe loading of ML model, scaler, and label encoder
crop_model, scaler, le = None, None, None
try:
    crop_model = pickle.load(open(MODEL_PATH, "rb"))
    scaler = pickle.load(open(SCALER_PATH, "rb"))
    le = pickle.load(open(ENCODER_PATH, "rb"))
    print("✅ Crop model loaded successfully from root.")
except FileNotFoundError:
    print("⚠️ Model files not found in root. Run train_model.py first.")

# Crop recommendation function
def recommend_crop_ml(N, P, K, ph):
    if crop_model is None:
        return ["Model not trained yet."]
    
    features = np.array([[N, P, K, ph]])
    features_scaled = scaler.transform(features)
    probs = crop_model.predict_proba(features_scaled)[0]
    threshold = 0.1
    indices = np.where(probs >= threshold)[0]
    if len(indices) == 0:
        indices = np.argsort(probs)[::-1][:3]
    crops = le.inverse_transform(indices[np.argsort(probs[indices])[::-1]])
    return list(crops)

# Home page
def home(request):
    # ✅ Restrict access to logged-in users only
    if not request.user.is_authenticated:
        return redirect('login_signup')

    recommended_crops = None

    if request.method == "POST":
        try:
            N = float(request.POST.get("N", 0))
            P = float(request.POST.get("P", 0))
            K = float(request.POST.get("K", 0))
            ph = float(request.POST.get("ph", 7))
            location = request.POST.get("location", "Delhi")

            # Fetch real-time weather data
            temperature, humidity, rainfall = fetch_weather_data(location)

            # Predict recommended crops
            recommended_crops = recommend_crop_ml(N, P, K, ph)

        except Exception as e:
            print("Error in recommendation:", e)
            recommended_crops = ["Error computing crops. Please try again"]

    # Render the main KrishiDisha page after login
    return render(request, 'weather/home.html', {
        'recommended_crops': recommended_crops,
        'user': request.user,  
    })

# Fetch weather by city name
def fetch_weather_data(location):
    API_KEY = "bda81b00fe284efbd2b0fcb3a1e5cc30"
    try:
        url = f"http://api.openweathermap.org/data/2.5/weather?q={location}&appid={API_KEY}&units=metric"
        response = requests.get(url).json()
        temp = response['main']['temp']
        humidity = response['main']['humidity']
        rainfall = response.get('rain', {}).get('1h', 0)
        return temp, humidity, rainfall
    except Exception as e:
        print("Error fetching weather:", e)
        return 25.0, 50.0, 0

# Fetch weather using GPS coordinates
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

def crop_search(request):
    query = request.GET.get("q", "")
    crops = []
    selected_crop = None
    resource_links = []

    if query:
        crops = CropInfo.objects.filter(name__icontains=query)
        if crops.exists():
            selected_crop = crops.first()
            if selected_crop.resource_links:
                resource_links = [link.strip() for link in selected_crop.resource_links.split(",")]
    else:
        crops = CropInfo.objects.all().order_by("name")

    return render(request, "weather/home.html", {
        "selected_crop": selected_crop,
        "all_crops": crops,
        "query": query,
        "resource_links": resource_links,
    })
