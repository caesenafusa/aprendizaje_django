from django.http import HttpResponse
from django.shortcuts import render

def home(request):
    return render(request,'inventario/home.html')

def RegresarAdso(request):
    return render(request,'learndjango/home.html')