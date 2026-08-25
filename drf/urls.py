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
from django.urls import include, path
from api.views import (
    catalogo, contacto, dashboard, detalle_mascota, guia, inicio, quienes_somos, solicitar_adopcion,
    vista_login, vista_logout,
)

urlpatterns = [
    # Vistas Principales
    path('', inicio, name='inicio'),
    path('catalogo/', catalogo, name='catalogo'),
    path('mascotas/<int:mascota_id>/', detalle_mascota, name='detalle_mascota'),
    path('dashboard/', dashboard, name='dashboard'),
    path('quienes-somos/', quienes_somos, name='quienes_somos'),
    path('guia/', guia, name='guia'),
    path('contacto/', contacto, name='contacto'),
    path('solicitudes/crear/', solicitar_adopcion, name='solicitar_adopcion'),

    # Autenticación
    path('login/', vista_login, name='login'),
    path('logout/', vista_logout, name='logout'),

    # Backend / DRF
    path('admin/', admin.site.urls),
    path('api/', include('api.urls')),
]