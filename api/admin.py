"""
=============================================================================
DESCRIPCIÓN: Registro de modelos en el administrador nativo de Django.
Permite al docente gestionar todos los datos desde /admin/.
=============================================================================
"""

from django.contrib import admin

from .models import Mascota, Refugio, SolicitudAdopcion


# Permite administrar refugios con busqueda por nombre y correo.
@admin.register(Refugio)
class RefugioAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'direccion', 'telefono', 'email')
    search_fields = ('nombre', 'email')


# Facilita revisar el estado, tipo y salud de cada mascota.
@admin.register(Mascota)
class MascotaAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'tipo', 'estado', 'refugio', 'salud_vacunado', 'salud_esterilizado')
    list_filter = ('tipo', 'estado', 'salud_vacunado', 'salud_esterilizado')
    search_fields = ('nombre', 'refugio__nombre')


# Muestra las solicitudes más recientes primero.
@admin.register(SolicitudAdopcion)
class SolicitudAdopcionAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre_solicitante', 'email', 'mascota', 'vivienda', 'fecha')
    list_filter = ('vivienda', 'fecha')
    search_fields = ('nombre_solicitante', 'email', 'mascota__nombre')