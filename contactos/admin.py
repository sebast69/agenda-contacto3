from django.contrib import admin
from django.http import HttpResponse
from .models import Contacto
import csv

def generar_csv_contactos(modeladmin, request, contactos):
    """Acción personalizada para exportar contactos a un archivo CSV."""
    respuesta = HttpResponse(content_type='text/csv')
    respuesta['Content-Disposition'] = 'attachment; filename="lista_contactos.csv"'

    escritor_csv = csv.writer(respuesta)
    # Cabeceras del archivo CSV
    escritor_csv.writerow(['Nombre', 'Teléfono', 'Correo electrónico', 'Creado en', 'Actualizado en'])

    for c in contactos:
        escritor_csv.writerow([
            c.nombre,
            c.telefono,
            c.correo,
            c.fecha_creacion.strftime('%d/%m/%Y %H:%M'),
            c.fecha_actualizacion.strftime('%d/%m/%Y %H:%M')
        ])

    return respuesta

generar_csv_contactos.short_description = "Descargar contactos seleccionados en formato CSV"


@admin.register(Contacto)
class ContactoAdministrador(admin.ModelAdmin):
    list_display = ('nombre', 'correo', 'telefono', 'fecha_creacion', 'fecha_actualizacion')
    search_fields = ('nombre', 'telefono', 'correo')
    list_filter = ('fecha_creacion', 'fecha_actualizacion')
    ordering = ('-fecha_creacion',)
    actions = [generar_csv_contactos]
