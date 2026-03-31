from django.urls import path
from . import views
app_name = "main"

urlpatterns = [

    path("", views.home_view, name="home_view"),
    path("about/", views.about_view, name="about_view"),
    path("password/generate/", views.psw_gen_view, name="psw_gen_view"),

]