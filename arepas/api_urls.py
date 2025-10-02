from django.urls import path
from .api_views import ArepaListAPI

urlpatterns = [
    path('arepas/', ArepaListAPI.as_view(), name='api_arepas'),
]
