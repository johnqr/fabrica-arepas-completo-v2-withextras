from django.urls import path
from . import geo_views

urlpatterns = [
    path('geolocalizacion/', geo_views.mapa_view, name='geolocalizacion'),
]
