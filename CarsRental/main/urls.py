from django.urls import path
from . import views 

app_name = "main"

urlpatterns = [
    path("",views.home_view),
    path("about",views.about_view, name="about"),
    path("password/generate/", views.password_gen, name="password_gen" )

]