from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('api/weather/', views.fetch_weather, name='fetch_weather'),
    path('crop-search/', views.crop_search, name='crop_search'),
]
