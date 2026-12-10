from django.contrib import admin
from django.http import HttpResponse
from openpyxl import Workbook
from .models import OrdenTrabajo, Repuesto, AdjuntoOrden, HistorialEstado


@admin.register(OrdenTrabajo)
class OrdenTrabajoAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'area_solicitante', 'prioridad', 'estado', 'responsable', 'fecha_limite', 'creado')
    list_filter = ('estado', 'prioridad', 'tipo_trabajo', 'creado')
    search_fields = ('titulo', 'descripcion', 'area_solicitante')
    readonly_fields = ('creado', 'modificado')
    list_editable = ('estado', 'prioridad')
    date_hierarchy = 'creado'
    ordering = ('-creado',)
    
    fieldsets = (
        ('Información Básica', {
            'fields': ('titulo', 'descripcion', 'area_solicitante', 'tipo_trabajo')
        }),
        ('Estado y Prioridad', {
            'fields': ('estado', 'prioridad')
        }),
        ('Fechas', {
            'fields': ('fecha_inicio', 'fecha_limite')
        }),
        ('Asignación', {
            'fields': ('responsable', 'creado_por')
        }),
        ('Notas', {
            'fields': ('notas',)
        }),
        ('Metadatos', {
            'fields': ('creado', 'modificado', 'modificado_por'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Repuesto)
class RepuestoAdmin(admin.ModelAdmin):
    list_display = ('descripcion', 'orden_trabajo', 'cantidad', 'costo_unitario', 'costo_total', 'creado')
    list_filter = ('creado',)
    search_fields = ('descripcion', 'orden_trabajo__titulo')
    readonly_fields = ('creado',)


@admin.register(AdjuntoOrden)
class AdjuntoOrdenAdmin(admin.ModelAdmin):
    list_display = ('archivo', 'orden_trabajo', 'subido_por', 'subido_en')
    list_filter = ('subido_en',)
    search_fields = ('archivo', 'orden_trabajo__titulo', 'subido_por__username')
    readonly_fields = ('subido_en',)
    date_hierarchy = 'subido_en'


@admin.register(HistorialEstado)
class HistorialEstadoAdmin(admin.ModelAdmin):
    list_display = ('orden_trabajo', 'estado_anterior', 'estado_nuevo', 'cambiado_por', 'cambiado_en')
    list_filter = ('estado_nuevo', 'cambiado_en')
    search_fields = ('orden_trabajo__titulo', 'cambiado_por__username', 'notas')
    readonly_fields = ('cambiado_en',)
    date_hierarchy = 'cambiado_en'
    ordering = ('-cambiado_en',)

