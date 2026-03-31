from django.shortcuts import render
from django.http import HttpRequest,HttpResponse
import random,string

# Create your views here.

def home_page(request:HttpRequest):
    return render(request,"main/home.html")

def about_page(request:HttpRequest):
    return render(request,"main/about.html")

def password_generator(request:HttpRequest):

    chars = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(chars) for i in range(10))
    return HttpResponse(f"Password: {password}")