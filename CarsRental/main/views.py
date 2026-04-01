from django.http import HttpRequest, HttpResponse
from django.shortcuts import render
import random
import string

def home_view(request: HttpRequest):
    return render(request, 'main/home.html')

def about_view(request: HttpRequest):
    return render(request, 'main/about.html')

def password_generator(request: HttpRequest):
    length = int(request.GET.get('length', 10)) 
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for _ in range(length))
    return HttpResponse(password)
