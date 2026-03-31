from django.shortcuts import render
from django.http import HttpResponse, HttpRequest
import string
import random   

# Create your views here.
def home_view(request: HttpRequest):
    return render(request, "main/home.html")

def about_view(request: HttpRequest):
    return render(request, "main/about.html")

def password_generate_view(request):
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for i in range(10))
    return render(request, 'main/password_generate.html', {'password': password})