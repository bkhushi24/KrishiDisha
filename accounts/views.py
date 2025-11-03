from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .models import UserProfile
import re

# Login & Signup combined page
def login_signup(request):
    if request.method == 'POST':
        if 'signup' in request.POST:
            # --- SIGNUP ---
            name = request.POST.get('name')
            email = request.POST.get('email')
            phone = request.POST.get('phone')
            password = request.POST.get('password')
            confirm_password = request.POST.get('confirm_password')

            # Regex validations
            if not re.match(r'^[A-Za-z\s]{3,}$', name):
                messages.error(request, "Invalid name. Use letters only.")
            elif not re.match(r'^[\w\.-]+@[\w\.-]+\.\w+$', email):
                messages.error(request, "Invalid email address.")
            elif not re.match(r'^\d{10}$', phone):
                messages.error(request, "Invalid phone number. Must be 10 digits.")
            elif len(password) < 6:
                messages.error(request, "Password too short.")
            elif password != confirm_password:
                messages.error(request, "Passwords do not match.")
            elif User.objects.filter(username=email).exists():
                messages.error(request, "Email already registered.")
            else:
                user = User.objects.create_user(
                    username=email,
                    email=email,
                    password=password,
                    first_name=name
                )
                user.save()
                # Create user profile
                UserProfile.objects.create(user=user, phone_number=phone)
                messages.success(request, "Signup successful! Please login.")
                return redirect('login_signup')

        elif 'login' in request.POST:
            # --- LOGIN ---
            email = request.POST.get('email')
            password = request.POST.get('password')
            user = authenticate(username=email, password=password)
            if user is not None:
                login(request, user)
                return redirect('/krishidisha/')
            else:
                messages.error(request, "Invalid credentials.")

    return render(request, 'accounts/login_signup.html')


# Profile page
def profile(request):
    if not request.user.is_authenticated:
        return redirect('login_signup')

    user = request.user
    profile, created = UserProfile.objects.get_or_create(user=user)

    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        password = request.POST.get('password')

        # Validation
        if not re.match(r'^[A-Za-z\s]{3,}$', name):
            messages.error(request, "Invalid name format.")
        elif not re.match(r'^[\w\.-]+@[\w\.-]+\.\w+$', email):
            messages.error(request, "Invalid email.")
        elif not re.match(r'^\d{10}$', phone):
            messages.error(request, "Invalid phone.")
        else:
            user.first_name = name
            user.email = email
            user.username = email
            if password:
                user.set_password(password)
            user.save()

            profile.phone_number = phone
            profile.save()

            messages.success(request, "Profile updated successfully.")
            if password:
                logout(request)
                return redirect('login_signup')

            return redirect('profile')

    return render(request, 'accounts/profile.html', {'user': user, 'profile': profile})


# Logout function
def logout_user(request):
    logout(request)
    return redirect('login_signup')
