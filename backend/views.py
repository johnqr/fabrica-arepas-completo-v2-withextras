from django.http import JsonResponse
from django.shortcuts import render
import requests
from arepas.models import Arepa



# Página principal
def home(request):
    """Muestra la página principal con las arepas activas."""
    arepas = Arepa.objects.filter(is_active=True)[:12]
    return render(request, 'index.html', {'arepas': arepas})


# API de geolocalización opcional
def obtener_direccion(request):
    """
    API que recibe coordenadas (lat, lon) y devuelve la dirección
    usando el servicio gratuito de OpenStreetMap (Nominatim).
    """
    lat = request.GET.get('lat')
    lon = request.GET.get('lon')

    if not lat or not lon:
        return JsonResponse({'error': 'Faltan parámetros lat o lon'}, status=400)

    try:
        url = f'https://nominatim.openstreetmap.org/reverse?format=jsonv2&lat={lat}&lon={lon}'
        response = requests.get(url, headers={'User-Agent': 'arepas-paisas'})
        data = response.json()
        direccion = data.get('display_name', 'Dirección no encontrada')
        return JsonResponse({'direccion': direccion})
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

def geolocalizacion(request):
    return render(request, 'index.html')  # o el template que quieras mostrar
