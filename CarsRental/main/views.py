from django.http import HttpResponse
import random
import string

def home(request):
    return HttpResponse("Hello World, This is my new HOME for Car Rentals Website ! we're excited to welcome you here.")

def about(request):
    return HttpResponse("Car rental services allow customers to rent vehicles for short periods of time. It is useful for travel, business trips, or temporary transportation needs.")

def generate_password(request):
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for i in range(10))
    return HttpResponse(password)