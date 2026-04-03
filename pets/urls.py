from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('register', views.register),
    path('login/', views.user_login, name='login'),
    path('login', views.user_login),
    path('logout/', views.user_logout, name='logout'),
    path('logout', views.user_logout),
]