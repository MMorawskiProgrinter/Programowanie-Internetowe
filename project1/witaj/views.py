from django.shortcuts import render
from django.http import HttpResponse

def hello(request):
    return HttpResponse("Witaj w Diango")

def hello_name(request, name) :
    return HttpResponse(f"Witaj, {name}!")

def hello_template(request, name):
    return render(request, "witaj/hello.html", {"name" : name})
# Create your views here.

