from django.http import HttpResponse
from django.shortcuts import render

def home(request):
    #return HttpResponse("<h1>INCURSIONANDO EN DJANGO ADSO 3293804</h1>")
    return render('request','home.html')

def creditos(request):
    return render('request','creditos.html')


