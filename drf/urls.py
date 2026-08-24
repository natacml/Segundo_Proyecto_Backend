"""
URL configuration for drf project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from api.views import (
    vista_inicio, vista_servicios, vista_contacto,
    vista_login, vista_logout, gestion_estudiantes,
    eliminar_estudiante, editar_estudiante
)

urlpatterns = [
    # Vistas Principales
    path('', vista_inicio, name='inicio'),
    path('servicios/', vista_servicios, name='servicios'),
    path('contacto/', vista_contacto, name='contacto'),

    # Autenticación
    path('login/', vista_login, name='login'),
    path('logout/', vista_logout, name='logout'),

    # Módulo de Estudiantes
    path('estudiantes/', gestion_estudiantes, name='gestion_estudiantes'),
    path('estudiantes/eliminar/<int:id>/', eliminar_estudiante, name='eliminar_estudiante'),
    path('estudiantes/editar/<int:id>/', editar_estudiante, name='editar_estudiante'),

    # Alias directos para editar y eliminar (evita el 404)
    path('eliminar/<int:id>/', eliminar_estudiante),
    path('editar/<int:id>/', editar_estudiante),

    # Backend / DRF
    path('admin/', admin.site.urls),
    path('api/', include('api.urls')),
]