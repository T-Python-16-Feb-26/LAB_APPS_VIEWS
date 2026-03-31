from django.shortcuts import render
from django.http import HttpRequest, HttpResponse
import random
import string


# Create your views here.
def home_view(request : HttpRequest):
    content = "Hello World, This is my new HOME for Car Rentals Website  ! we're excited to welcome you here."
    return HttpResponse(content)

def about_view(request : HttpRequest):
    return HttpResponse("we are renting cars only.") 

def generate_password_view(request : HttpRequest):
    length = 10  
    chars = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(chars) for _ in range(length))
    return HttpResponse(password)

    
