"""
=============================================================================
DESCRIPCIÓN: Registro de modelos en el administrador nativo de Django.
Permite al docente gestionar todos los datos desde /admin/.
=============================================================================
"""

from django.contrib import admin
from .models import programmer, RegistroEstudiante

# Configuraciones visuales para el panel de administración
@admin.register(RegistroEstudiante)
class RegistroEstudianteAdmin(admin.ModelAdmin):
    list_display = ('id', 'numero_estudiante', 'nombre_titular', 'salon', 'clase')
    search_fields = ('nombre_titular', 'clase')
    list_filter = ('clase', 'salon')

@admin.register(programmer)
class ProgrammerAdmin(admin.ModelAdmin):
    list_display = ('id', 'fullname', 'nickname', 'language', 'age', 'is_active')
    search_fields = ('fullname', 'nickname', 'language')
    list_filter = ('language', 'is_active')