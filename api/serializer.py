# pyrefly: ignore [missing-import]
from rest_framework import serializers
from .models import programmer, RegistroEstudiante

class ProgrammerSerializer(serializers.ModelSerializer):
    class Meta:
        model = programmer
        fields = '__all__'

class RegistroEstudianteSerializer(serializers.ModelSerializer):
    class Meta:
        model = RegistroEstudiante
        fields = '__all__'