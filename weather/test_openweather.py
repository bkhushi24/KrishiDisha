import requests

API_KEY = "bda81b00fe284efbd2b0fcb3a1e5cc30"  # <-- replace with your actual key
lat, lon = 28.6139, 77.2090  # Delhi example

url = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={API_KEY}&units=metric"

response = requests.get(url)
print("Status Code:", response.status_code)
print("Response Snippet:", response.text[:500])

