from django.contrib.auth.models import Group, User
from rest_framework import serializers 
from .models import Contacto

class contactoserializer(serializers.hyperlinkenModelserializer):
    class meta:
        model = Contacto
        fields = [
            "url",
            "nommbre",
            "descripcion",
            "precio",
            "stock",
        ]