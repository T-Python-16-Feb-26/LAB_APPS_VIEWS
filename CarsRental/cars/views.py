from django.http import HttpResponse
import random
import string

def home(request):
    return HttpResponse("Hello World, This is my new HOME for Car Rentals Website! we're excited to welcome you here.")

def about(request):
    return HttpResponse("Car rental services allow users to rent vehicles for short or long periods, providing flexibility and convenience for travel.")

def generate_password(request):
    characters = string.ascii_letters + string.digits + "!@#$%^&*"
    password = ''.join(random.choice(characters) for i in range(10))
    return HttpResponse(password)