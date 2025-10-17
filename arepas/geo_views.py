from django.http import JsonResponse
from django.shortcuts import render
import requests

def direccion_desde_coordenadas(request):
    """Convierte coordenadas (lat, lon) en dirección usando Nominatim (OpenStreetMap)"""
    lat = request.GET.get('lat')
    lon = request.GET.get('lon')

    if not lat or not lon:
        return JsonResponse({'error': 'Faltan coordenadas'}, status=400)

    try:
        url = f"https://nominatim.openstreetmap.org/reverse?format=jsonv2&lat={lat}&lon={lon}"
        headers = {'User-Agent': 'arepas-app/1.0'}
        response = requests.get(url, headers=headers)
        data = response.json()

        direccion = data.get('display_name', 'Dirección no disponible')
        return JsonResponse({'direccion': direccion})
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)


def mapa_view(request):
    """Muestra la página con el mapa y el botón de geolocalización."""
    return render(request, 'index.html')
