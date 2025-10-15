from django.contrib import admin
from django.urls import path,include
from weather import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('krishidisha/', views.home, name='home'),
    path('krishidisha/api/weather/', views.fetch_weather, name='fetch_weather'),
    path('ai/', include('ai_search.urls')),
]
