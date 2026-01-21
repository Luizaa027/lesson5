from django.shortcuts import render
from apps.base.models import Settings
# Create your views here.

def index(request):
    settings = Settings.objects.latest('id')
    return render(request, "index.html")

def contacts(request): 
    return render(request, "contact.html")  

def menu(request):
    return render(request, "menu.html")  