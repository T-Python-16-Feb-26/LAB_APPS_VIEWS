from django.utils.crypto import get_random_string
from django.shortcuts import render
from django.http import HttpRequest,HttpResponse


# Create your views here.
def home_view(request: HttpRequest):
    return render(request, "main/home.html") 

def about_view(request: HttpRequest):
    return render(request, "main/about.html")

def password_view(request: HttpRequest):
    random_pass = get_random_string(length=10)
    return render(request, "main/password.html", {"generated_password": random_pass})