from django.contrib import admin
from .models import Llegada

@admin.register(Llegada)
class LlegadaAdmin(admin.ModelAdmin):
    list_display = ['area_solicitante_req', 'articulos', 'almacen', 'estado', 'um', 'cantidad', 'llegada', 'observaciones']
    list_filter = ['llegada', 'area_solicitante_req']
    search_fields = ['articulos', 'area_solicitante_req']
    ordering = ['-llegada']
