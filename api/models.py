# pyrefly: ignore [missing-import]
from django.db import models

# Create your models here.
class programmer(models.Model):
    fullname = models.CharField(max_length=100)
    nickname = models.CharField(max_length=100)
    language = models.CharField(max_length=100)
    age = models.PositiveSmallIntegerField()
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.fullname

class RegistroEstudiante(models.Model):
    numero_estudiante = models.IntegerField()
    nombre_titular = models.CharField(max_length=100)
    salon = models.IntegerField()
    clase = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.numero_estudiante} - {self.clase}"
    


