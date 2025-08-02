from rest_framework import serializers
from .models import Oquvmarkaz

class Oquvmarkazserializer(serializers.ModelSerializer):
    class Meta:
        model = Oquvmarkaz
        fields = '__all__'