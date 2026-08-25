"""Rutas de la API REST del portal de adopcion."""

from django.urls import include, path
from rest_framework.routers import DefaultRouter

from . import views


# El router genera automaticamente las rutas de lista, detalle y CRUD.
router = DefaultRouter()
router.register(r'refugios', views.RefugioViewSet, basename='refugio')
router.register(r'mascotas', views.MascotaViewSet, basename='mascota')
router.register(r'solicitudes', views.SolicitudAdopcionViewSet, basename='solicitud-adopcion')


# Estas rutas quedan disponibles bajo el prefijo /api/ del proyecto.
urlpatterns = [
    path('', include(router.urls)),
]
