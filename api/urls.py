from django.urls import path, include
from rest_framework import routers
from api import views

router = routers.DefaultRouter()
router.register(r'programmers', views.ProgrammerViewSet)
router.register(r'estudiantes', views.RegistroEstudianteViewSet)

urlpatterns = [
    path('', include(router.urls)),
]