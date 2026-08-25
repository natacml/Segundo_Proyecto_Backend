"""ViewSets de la API y vistas HTML del portal de adopcion."""

from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.db import transaction
from django.shortcuts import redirect, render
from django_filters import rest_framework as filters
from rest_framework import viewsets
from rest_framework.filters import SearchFilter

from .models import Mascota, Refugio, SolicitudAdopcion
from .serializer import MascotaSerializer, RefugioSerializer, SolicitudAdopcionSerializer


# Obtiene el refugio predeterminado y lo crea si la base esta vacia.
def get_default_refugio():
    refugio = Refugio.objects.order_by('id').first()
    if refugio is None:
        refugio = Refugio.objects.create(
            nombre='Refugio Principal',
            direccion='Direccion pendiente de actualizar',
            telefono='0000000000',
            email='contacto@refugioprincipal.local',
        )
    return refugio


# Inserta datos de demostracion solo cuando el catalogo todavia esta vacio.
def ensure_seed_data():
    refugio = get_default_refugio()
    if Mascota.objects.exists():
        return
    Mascota.objects.bulk_create([
        Mascota(nombre='Luna', tipo=Mascota.Tipo.PERRO, edad=2, tamano='Mediano', descripcion='Cariñosa, activa y lista para compartir paseos.', salud_vacunado=True, salud_esterilizado=True, sociable_ninos=True, refugio=refugio),
        Mascota(nombre='Milo', tipo=Mascota.Tipo.GATO, edad=1, tamano='Pequeno', descripcion='Un gato tranquilo que disfruta los espacios seguros.', salud_vacunado=True, sociable_animales=True, refugio=refugio),
        Mascota(nombre='Bruno', tipo=Mascota.Tipo.PERRO, edad=8, tamano='Grande', descripcion='Noble y tranquilo, busca una familia con tiempo.', salud_vacunado=True, salud_esterilizado=True, refugio=refugio),
    ])


# Define filtros de negocio para el catalogo de mascotas.
class MascotaFilter(filters.FilterSet):
    edad_grupo = filters.CharFilter(method='filtrar_edad')
    ubicacion = filters.CharFilter(method='filtrar_ubicacion')

    class Meta:
        model = Mascota
        fields = ('tipo', 'estado', 'tamano', 'edad_grupo', 'ubicacion')

    # Convierte las categorias del frontend a rangos de edad.
    def filtrar_edad(self, queryset, name, value):
        rangos = {'Cachorro': (0, 1), 'Adulto': (2, 7), 'Senior': (8, None)}
        minimo_maximo = rangos.get(value)
        if not minimo_maximo:
            return queryset
        minimo, maximo = minimo_maximo
        queryset = queryset.filter(edad__gte=minimo)
        return queryset.filter(edad__lte=maximo) if maximo else queryset

    # Busca la ubicacion en el nombre o direccion del refugio.
    def filtrar_ubicacion(self, queryset, name, value):
        return queryset.filter(refugio__nombre__icontains=value) | queryset.filter(refugio__direccion__icontains=value)


# ViewSet CRUD para refugios.
class RefugioViewSet(viewsets.ModelViewSet):
    queryset = Refugio.objects.order_by('id')
    serializer_class = RefugioSerializer


# ViewSet CRUD para mascotas.
class MascotaViewSet(viewsets.ModelViewSet):
    queryset = Mascota.objects.select_related('refugio').order_by('id')
    serializer_class = MascotaSerializer
    filter_backends = (filters.DjangoFilterBackend, SearchFilter)
    filterset_class = MascotaFilter
    search_fields = ('nombre', 'descripcion', 'refugio__nombre')

    # Completa el refugio automaticamente cuando el JSON no lo incluye.
    def perform_create(self, serializer):
        refugio = serializer.validated_data.get('refugio') or get_default_refugio()
        serializer.save(refugio=refugio)


# ViewSet CRUD para solicitudes de adopcion.
class SolicitudAdopcionViewSet(viewsets.ModelViewSet):
    queryset = SolicitudAdopcion.objects.select_related('mascota').order_by('id')
    serializer_class = SolicitudAdopcionSerializer

    # Actualiza el estado de la mascota al aceptar una solicitud valida.
    @transaction.atomic
    def perform_create(self, serializer):
        solicitud = serializer.save()
        Mascota.objects.filter(id=solicitud.mascota_id, estado=Mascota.Estado.DISPONIBLE).update(estado=Mascota.Estado.EN_PROCESO)


# Muestra la portada con las mascotas actualmente disponibles.
def inicio(request):
    ensure_seed_data()
    mascotas = Mascota.objects.filter(estado=Mascota.Estado.DISPONIBLE).select_related('refugio')
    return render(request, 'inicio.html', {'mascotas': mascotas})


# Permite que un refugio publique una mascota desde el dashboard.
def dashboard(request):
    ensure_seed_data()
    refugios = Refugio.objects.all()
    if request.method == 'POST':
        # Extrae cada campo del formulario tradicional antes de persistirlo.
        nombre = request.POST.get('nombre', '').strip() or 'Mascota sin nombre'
        tipo = request.POST.get('tipo', Mascota.Tipo.OTRO)
        edad = request.POST.get('edad') or 0
        tamano = request.POST.get('tamano', '').strip() or 'Mediano'
        descripcion = request.POST.get('descripcion', '').strip()
        historial_medico = request.POST.get('historial_medico', '').strip()
        imagen_url = request.POST.get('imagen_url', '').strip()
        refugio_id = request.POST.get('refugio')
        refugio = Refugio.objects.filter(id=refugio_id).first() if refugio_id else get_default_refugio()
        if refugio is None:
            refugio = get_default_refugio()
        # Crea explicitamente el registro para que quede almacenado en SQLite.
        Mascota.objects.create(
            nombre=nombre,
            tipo=tipo,
            edad=edad,
            tamano=tamano,
            descripcion=descripcion,
            historial_medico=historial_medico,
            imagen_url=imagen_url,
            refugio=refugio,
            salud_vacunado=request.POST.get('salud_vacunado') == 'on',
            salud_esterilizado=request.POST.get('salud_esterilizado') == 'on',
            sociable_ninos=request.POST.get('sociable_ninos') == 'on',
            sociable_animales=request.POST.get('sociable_animales') == 'on',
        )
        messages.success(request, 'Mascota publicada correctamente.')
        return redirect('catalogo')
    return render(request, 'dashboard.html', {'refugios': refugios})


# Muestra la ficha medica y social de una mascota concreta.
def detalle_mascota(request, mascota_id):
    mascota = Mascota.objects.select_related('refugio').get(id=mascota_id)
    return render(request, 'detalle_mascota.html', {'mascota': mascota})


# Muestra la guia de adopcion y las preguntas frecuentes.
def guia(request):
    return render(request, 'guia.html')


# Muestra el catalogo completo con filtro opcional por tipo.
def catalogo(request):
    ensure_seed_data()
    mascotas = Mascota.objects.select_related('refugio').all()
    tipo = request.GET.get('tipo')
    if tipo in Mascota.Tipo.values:
        mascotas = mascotas.filter(tipo=tipo)
    return render(request, 'catalogo.html', {'mascotas': mascotas, 'tipo_actual': tipo})


# Presenta informacion general y valores del refugio.
def quienes_somos(request):
    refugios = Refugio.objects.all()
    return render(request, 'quienes_somos.html', {'refugios': refugios})


# Presenta los canales de contacto del portal.
def contacto(request):
    return render(request, 'contacto.html')


# Guarda solicitudes enviadas desde el formulario de adopcion.
def solicitar_adopcion(request):
    if request.method == 'POST':
        datos = {
            'nombre_solicitante': request.POST.get('nombre_solicitante', '').strip(),
            'email': request.POST.get('email', '').strip(),
            'telefono': request.POST.get('telefono', '').strip(),
            'vivienda': request.POST.get('vivienda', ''),
            'motivo': request.POST.get('motivo', '').strip(),
            'compromiso_esterilizacion': request.POST.get('compromiso_esterilizacion') == 'true',
            'mascota': request.POST.get('mascota', ''),
        }
        serializer = SolicitudAdopcionSerializer(data=datos)
        if serializer.is_valid():
            solicitud = serializer.save()
            Mascota.objects.filter(id=solicitud.mascota_id, estado=Mascota.Estado.DISPONIBLE).update(estado=Mascota.Estado.EN_PROCESO)
            messages.success(request, 'Recibimos tu solicitud. Te contactaremos pronto.')
        else:
            messages.error(request, 'Revisa los datos del formulario e intentalo de nuevo.')
    return redirect(request.POST.get('next', 'inicio'))


# Conserva el acceso al login existente para administracion del proyecto.
def vista_login(request):
    if request.user.is_authenticated:
        return redirect('inicio')
    if request.method == 'POST':
        usuario = request.POST.get('username')
        clave = request.POST.get('password')
        user = authenticate(request, username=usuario, password=clave)
        if user is not None:
            login(request, user)
            return redirect('inicio')
        messages.error(request, 'Usuario o contrasena incorrectos.')
    return render(request, 'login.html')


# Cierra la sesion administrativa y vuelve al formulario de acceso.
def vista_logout(request):
    logout(request)
    return redirect('login')
