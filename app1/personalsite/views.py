from django.http import HttpResponse
from django.template import loader
from django.shortcuts import render

def home(request):
    return HttpResponse('Hello, welcome to my personal website AKA my first ever individual project!')

def general(request):
    template = loader.get_template('personalsite/general.html')
    return render(request, 'personalsite/general.html')

def social(request):
    return HttpResponse('This is the social page of my personal website!')

def about(request):
    return HttpResponse('This is the about page of my personal website!')

def repository(request):
    return HttpResponse('This is the repository page of my personal website!')

def documentation(request):
    return HttpResponse('This is the documentation page of my personal website!')