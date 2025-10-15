from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),  # homepage
    path('api/weather/', views.fetch_weather, name='fetch_weather'),  # API endpoint
]
