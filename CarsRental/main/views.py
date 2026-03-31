from django.shortcuts import render
from django.http import HttpRequest, HttpResponse
import string
import random

# Create your views here.
def home_view(request : HttpRequest):


    return render(request, "main/home.html")

def about_view(request : HttpRequest):

    return render(request, "main/about.html")

def psw_gen_view(request : HttpRequest):

    characters = string.ascii_letters + string.digits + string.punctuation
    password = ""
    for i in range(10):
        password += random.choice(characters)

    return HttpResponse(f"your password is: {password}")
