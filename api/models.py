"""Modelos principales del portal de adopcion de mascotas."""

from django.db import models


# Representa un refugio que publica mascotas en el portal.
class Refugio(models.Model):
    nombre = models.CharField(max_length=150)
    direccion = models.CharField(max_length=255)
    telefono = models.CharField(max_length=30)
    email = models.EmailField()

    def __str__(self):
        return self.nombre


# Catalogo de animales disponibles para adopcion.
class Mascota(models.Model):
    class Tipo(models.TextChoices):
        PERRO = 'Perro', 'Perro'
        GATO = 'Gato', 'Gato'
        OTRO = 'Otro', 'Otro'

    class Estado(models.TextChoices):
        DISPONIBLE = 'Disponible', 'Disponible'
        EN_PROCESO = 'En Proceso', 'En Proceso'
        ADOPTADO = 'Adoptado', 'Adoptado'

    nombre = models.CharField(max_length=100, default='Mascota sin nombre')
    tipo = models.CharField(max_length=20, choices=Tipo.choices, default=Tipo.OTRO)
    edad = models.PositiveIntegerField(default=0, help_text='Edad aproximada en anos.')
    tamano = models.CharField(max_length=30, default='Mediano')
    estado = models.CharField(max_length=20, choices=Estado.choices, default=Estado.DISPONIBLE)
    descripcion = models.TextField(default='', blank=True)
    historial_medico = models.TextField(blank=True)
    salud_vacunado = models.BooleanField(default=False)
    salud_esterilizado = models.BooleanField(default=False)
    sociable_ninos = models.BooleanField(default=False)
    sociable_animales = models.BooleanField(default=False)
    imagen_url = models.URLField(default='', blank=True)
    refugio = models.ForeignKey(Refugio, on_delete=models.SET_NULL, null=True, blank=True, related_name='mascotas')

    def __str__(self):
        return self.nombre


# Solicitud enviada por una persona interesada en adoptar una mascota.
class SolicitudAdopcion(models.Model):
    class Vivienda(models.TextChoices):
        CASA = 'Casa', 'Casa'
        DEPTO = 'Depto', 'Depto'

    nombre_solicitante = models.CharField(max_length=150)
    email = models.EmailField()
    telefono = models.CharField(max_length=30)
    vivienda = models.CharField(max_length=10, choices=Vivienda.choices)
    motivo = models.TextField()
    compromiso_esterilizacion = models.BooleanField(default=False)
    mascota = models.ForeignKey(Mascota, on_delete=models.PROTECT, related_name='solicitudes')
    fecha = models.DateField(auto_now_add=True)

    def __str__(self):
        return f'{self.nombre_solicitante} - {self.mascota}'
