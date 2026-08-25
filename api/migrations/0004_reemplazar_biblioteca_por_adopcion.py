# Migracion generada y ordenada para sustituir el esquema anterior.
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):
    dependencies = [
        ('api', '0003_autor_editorial_lector_libro_libroautor_and_more'),
    ]

    operations = [
        # Se eliminan primero las tablas antiguas y sus relaciones dependientes.
        migrations.DeleteModel(name='LibroAutor'),
        migrations.DeleteModel(name='LibroEditorial'),
        migrations.DeleteModel(name='Pristano'),
        migrations.DeleteModel(name='Libro'),
        migrations.DeleteModel(name='Autor'),
        migrations.DeleteModel(name='Editorial'),
        migrations.DeleteModel(name='Lector'),
        migrations.DeleteModel(name='programmer'),
        migrations.DeleteModel(name='RegistroEstudiante'),
        # Se crea el nuevo modelo de refugios.
        migrations.CreateModel(
            name='Refugio',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('nombre', models.CharField(max_length=150)),
                ('direccion', models.CharField(max_length=255)),
                ('telefono', models.CharField(max_length=30)),
                ('email', models.EmailField(max_length=254)),
            ],
        ),
        # Se crea el catalogo de mascotas con sus opciones de negocio.
        migrations.CreateModel(
            name='Mascota',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('nombre', models.CharField(max_length=100)),
                ('tipo', models.CharField(choices=[('Perro', 'Perro'), ('Gato', 'Gato'), ('Otro', 'Otro')], max_length=20)),
                ('edad', models.PositiveIntegerField(help_text='Edad aproximada en anos.')),
                ('tamano', models.CharField(max_length=30)),
                ('estado', models.CharField(choices=[('Disponible', 'Disponible'), ('En Proceso', 'En Proceso'), ('Adoptado', 'Adoptado')], default='Disponible', max_length=20)),
                ('salud_vacunado', models.BooleanField(default=False)),
                ('salud_esterilizado', models.BooleanField(default=False)),
                ('imagen_url', models.URLField(blank=True)),
                ('refugio', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='mascotas', to='api.refugio')),
            ],
        ),
        # Se registran las solicitudes y su mascota asociada.
        migrations.CreateModel(
            name='SolicitudAdopcion',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('nombre_solicitante', models.CharField(max_length=150)),
                ('email', models.EmailField(max_length=254)),
                ('telefono', models.CharField(max_length=30)),
                ('vivienda', models.CharField(choices=[('Casa', 'Casa'), ('Depto', 'Depto')], max_length=10)),
                ('motivo', models.TextField()),
                ('fecha', models.DateField(auto_now_add=True)),
                ('mascota', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='solicitudes', to='api.mascota')),
            ],
        ),
    ]
