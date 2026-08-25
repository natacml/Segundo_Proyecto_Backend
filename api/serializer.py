"""Serializadores REST para los modelos de adopcion."""

import re

from rest_framework import serializers

from .models import Mascota, Refugio, SolicitudAdopcion


# Expone todos los campos y permite gestionar refugios desde la API.
class RefugioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Refugio
        fields = '__all__'


# Expone el catalogo completo de mascotas y sus datos de salud.
class MascotaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Mascota
        fields = '__all__'


# Expone las solicitudes y la mascota asociada a cada una.
class SolicitudAdopcionSerializer(serializers.ModelSerializer):
    class Meta:
        model = SolicitudAdopcion
        fields = '__all__'

    # Comprueba un telefono util antes de crear la solicitud.
    def validate_telefono(self, value):
        if not re.fullmatch(r'[0-9()+\- .]{7,30}', value):
            raise serializers.ValidationError('Introduce un telefono valido.')
        return value

    # Impide enviar solicitudes para mascotas que ya no estan disponibles.
    def validate_mascota(self, value):
        if value.estado != Mascota.Estado.DISPONIBLE:
            raise serializers.ValidationError('Esta mascota ya no esta disponible.')
        return value
