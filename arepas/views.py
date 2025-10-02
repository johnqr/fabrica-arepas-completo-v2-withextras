from django.shortcuts import render
from .models import Arepa

def home(request):
    arepas = Arepa.objects.filter(is_active=True)[:12]
    return render(request, 'index.html', { 'arepas': arepas })
