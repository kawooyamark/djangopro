from django.urls import path
from . import views



urlpatterns = [
    path('login/', views.login_detail, name= "login"),
    path('register/',views.register_detail, name= "register"),

]