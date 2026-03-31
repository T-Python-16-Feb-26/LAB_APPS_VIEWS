from django.urls import path
from . import views

app_name="main"

urlpatterns=[
    path("",views.home_page, name="home_page"),

    path("about/",views.about_page, name="about_page"),

    path("password/generator/",views.password_generator,name="password_generator")
]