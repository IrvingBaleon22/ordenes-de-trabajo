from django.contrib import admin
from .models import Articulo

@admin.register(Articulo)
class ArticuloAdmin(admin.ModelAdmin):
    list_display = ('articulo_microsip', 'articulo', 'empresa', 'linea', 'um', 'grupo')
    search_fields = ('articulo_microsip', 'articulo', 'empresa', 'linea')
    list_filter = ('empresa', 'linea', 'um', 'grupo')
