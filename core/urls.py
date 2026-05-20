from django.urls import path
from core import views

urlpatterns = [
    path('', views.home, name='home'),
    path('exercice/', views.exercice, name='exercice'),
    path('exceptions/', views.exceptions, name='exceptions'),
    path('poo/', views.poo, name='poo'),
]
