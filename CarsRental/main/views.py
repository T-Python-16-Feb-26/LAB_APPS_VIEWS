from django.shortcuts import render
from django.http import HttpRequest, HttpResponse
import random
import string
# Create your views here.
def home_view(request):
    return render(request,"main/home_view.html")

def about_view(request):
    return render(request, "main/about_view.html")

def password_gen(request):
    length = 10
    chars = string.ascii_letters + string.punctuation
    password = ""
    for i in range(length):
        password += random.choice(chars)
    return render(request,"main/password_gen.html",{"password": password})