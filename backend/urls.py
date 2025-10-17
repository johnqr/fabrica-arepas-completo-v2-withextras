from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView
from . import views



urlpatterns = [
    path('', views.geolocalizacion, name='geolocalizacion'),
    path('admin/', admin.site.urls),
    path('geolocalizacion/', include('arepas.urls')),
    path('', RedirectView.as_view(url='/geolocalizacion/', permanent=False)),
]
