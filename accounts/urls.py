from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_signup, name='login_signup'),
    path('logout/', views.logout_user, name='logout_user'),
    path('profile/', views.profile, name='profile'),
]
