from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from rest_framework import viewsets
from .serializer import ProgrammerSerializer, RegistroEstudianteSerializer 
from .models import programmer, RegistroEstudiante

# ==========================================
# 1. VIEWSETS PARA LA API REST (DRF)
# ==========================================

class ProgrammerViewSet(viewsets.ModelViewSet):
    queryset = programmer.objects.all()
    serializer_class = ProgrammerSerializer

class RegistroEstudianteViewSet(viewsets.ModelViewSet):
    queryset = RegistroEstudiante.objects.all()
    serializer_class = RegistroEstudianteSerializer


# ==========================================
# 2. VISTAS PÚBLICAS E INFORMATIVAS
# ==========================================

@login_required(login_url='login')
def vista_inicio(request):
    if request.method == 'POST':
        numero_estudiante = request.POST.get('numero_estudiante')
        nombre_titular = request.POST.get('nombre_titular')
        salon = request.POST.get('salon')
        clase = request.POST.get('clase')

        if numero_estudiante and nombre_titular and salon and clase:
            RegistroEstudiante.objects.create(
                numero_estudiante=int(numero_estudiante),
                nombre_titular=nombre_titular,
                salon=int(salon),
                clase=clase
            )
        return redirect('inicio')

    estudiantes = RegistroEstudiante.objects.all().order_by('-id')
    return render(request, 'inicio.html', {'estudiantes': estudiantes})

@login_required(login_url='login')
def vista_servicios(request):
    return render(request, 'servicios.html')

@login_required(login_url='login')
def vista_contacto(request):
    return render(request, 'contacto.html')


# ==========================================
# 3. SISTEMA DE AUTENTICACIÓN (LOGIN / LOGOUT)
# ==========================================

def vista_login(request):
    if request.user.is_authenticated:
        return redirect('inicio')
        
    if request.method == 'POST':
        usuario = request.POST.get('username')
        clave = request.POST.get('password')
        user = authenticate(request, username=usuario, password=clave)
        if user is not None:
            login(request, user)
            next_url = request.GET.get('next', 'inicio')
            return redirect(next_url)
        else:
            messages.error(request, 'Usuario o contraseña incorrectos.')
            
    return render(request, 'login.html')

def vista_logout(request):
    logout(request)
    return redirect('login')


# ==========================================
# 4. MÓDULO CRUD DE REGISTROS (ESTUDIANTES)
# ==========================================

@login_required(login_url='login')
def gestion_estudiantes(request):
    if request.method == 'POST':
        numero_estudiante = request.POST.get('numero_estudiante')
        nombre_titular = request.POST.get('nombre_titular')
        salon = request.POST.get('salon')
        clase = request.POST.get('clase')

        if numero_estudiante and nombre_titular and salon and clase:
            RegistroEstudiante.objects.create(
                numero_estudiante=int(numero_estudiante),
                nombre_titular=nombre_titular,
                salon=int(salon),
                clase=clase
            )
        return redirect('gestion_estudiantes')

    estudiantes = RegistroEstudiante.objects.all().order_by('-id')
    return render(request, 'estudiantes.html', {'estudiantes': estudiantes})

@login_required(login_url='login')
def eliminar_estudiante(request, id):
    estudiante = get_object_or_404(RegistroEstudiante, id=id)
    estudiante.delete()
    return redirect(request.META.get('HTTP_REFERER', 'inicio'))

@login_required(login_url='login')
def editar_estudiante(request, id):
    estudiante = get_object_or_404(RegistroEstudiante, id=id)
    if request.method == 'POST':
        estudiante.numero_estudiante = int(request.POST.get('numero_estudiante'))
        estudiante.nombre_titular = request.POST.get('nombre_titular')
        estudiante.salon = int(request.POST.get('salon'))
        estudiante.clase = request.POST.get('clase')
        estudiante.save()
        return redirect('gestion_estudiantes')
    
    return render(request, 'editar.html', {'estudiante': estudiante})