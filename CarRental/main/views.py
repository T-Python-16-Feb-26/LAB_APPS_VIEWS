from django.shortcuts import render
import random

def home(request):
    return render(request, 'main/home.html')

def about(request):
    return render(request, 'main/about.html')

def generate_password(request):
    chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890!@#$%"
    
    password = ""
    for i in range(10):
        password += random.choice(chars)

    return render(request, 'main/password.html', {'password': password})