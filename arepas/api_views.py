from rest_framework import generics
from .models import Arepa
from .serializers import ArepaSerializer

class ArepaListAPI(generics.ListAPIView):
    queryset = Arepa.objects.filter(is_active=True).order_by('-created_at')
    serializer_class = ArepaSerializer
    pagination_class = None
