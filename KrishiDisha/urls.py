from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', lambda request: redirect('login_signup')),  # 👈 redirect root to login
    path('accounts/', include('accounts.urls')),          # 👈 new accounts app
    path('krishidisha/', include('weather.urls')),        # your main app
]