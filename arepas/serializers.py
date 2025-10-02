from rest_framework import serializers
from .models import Arepa

class ArepaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Arepa
        fields = ('id','name','description','price','image')
