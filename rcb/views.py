from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def caption(request):
    return HttpResponse('<h1>Virat</h1>')

def vicecaption(request):
    return HttpResponse('<h1>scass</h1>')