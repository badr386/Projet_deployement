from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

def exercice(request):
    return render(request, 'exercice.html')

def exceptions(request):
    return render(request, 'exceptions.html')

def poo(request):
    return render(request, 'poo.html')
