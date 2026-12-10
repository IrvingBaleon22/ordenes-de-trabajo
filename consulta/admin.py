from django.contrib import admin
from django.http import HttpResponse
from openpyxl import Workbook
from .models import Consulta, Comment, PurchaseItem, DocumentAttachment, StatusChangeHistory

@admin.register(Consulta)
class ConsultaAdmin(admin.ModelAdmin):
    list_display = ('title', 'empresa', 'estado', 'prioridad', 'creado_por', 'creado')
    list_filter = ('estado', 'prioridad', 'empresa', 'creado')
    search_fields = ('title', 'empresa', 'usuario_solicitante', 'id_doc')
    readonly_fields = ('creado', 'modificado')
    actions = ['export_to_excel']

    def export_to_excel(self, request, queryset):
        # Create a workbook and add a worksheet
        wb = Workbook()
        ws = wb.active
        ws.title = "Consultas"

        # Define the headers
        headers = [
            'ID', 'Título', 'Empresa', 'Área Solicitante', 'Usuario Solicitante',
            'Motivo', 'Estado', 'Flag Estado', 'ID Doc', 'Tipo Doc', 'Folio Doc',
            'Fecha Emisión', 'Prioridad', 'Fecha Recibo', 'Recibida Por',
            'Fecha Término', 'Depto Destinado', 'No CC', 'Centro Costo',
            'Creado', 'Creado Por', 'Situación Req', 'Modificado', 'Modificado Por',
            'Autorizador 1', 'Cargo 1', 'Firma Digital 1', 'Nombre Autorizador 1',
            'Autorizador 2', 'Cargo 2', 'Firma Digital 2', 'Nombre Autorizador 2'
        ]

        # Write headers
        for col_num, header in enumerate(headers, 1):
            ws.cell(row=1, column=col_num, value=header)

        # Write data
        for row_num, consulta in enumerate(queryset, 2):
            ws.cell(row=row_num, column=1, value=consulta.id)
            ws.cell(row=row_num, column=2, value=consulta.title)
            ws.cell(row=row_num, column=3, value=consulta.empresa)
            ws.cell(row=row_num, column=4, value=consulta.area_solicitante)
            ws.cell(row=row_num, column=5, value=consulta.usuario_solicitante)
            ws.cell(row=row_num, column=6, value=consulta.motivo)
            ws.cell(row=row_num, column=7, value=consulta.estado)
            ws.cell(row=row_num, column=8, value=consulta.flag_estado)
            ws.cell(row=row_num, column=9, value=consulta.id_doc)
            ws.cell(row=row_num, column=10, value=consulta.tipo_doc)
            ws.cell(row=row_num, column=11, value=consulta.folio_doc)
            ws.cell(row=row_num, column=12, value=consulta.fecha_emision.strftime('%Y-%m-%d %H:%M:%S') if consulta.fecha_emision else '')
            ws.cell(row=row_num, column=13, value=consulta.prioridad)
            ws.cell(row=row_num, column=14, value=consulta.fecha_recibo.strftime('%Y-%m-%d %H:%M:%S') if consulta.fecha_recibo else '')
            ws.cell(row=row_num, column=15, value=consulta.recibida_por)
            ws.cell(row=row_num, column=16, value=consulta.fecha_termino.strftime('%Y-%m-%d %H:%M:%S') if consulta.fecha_termino else '')
            ws.cell(row=row_num, column=17, value=consulta.depto_destinado)
            ws.cell(row=row_num, column=18, value=consulta.no_cc)
            ws.cell(row=row_num, column=19, value=consulta.centro_costo)
            ws.cell(row=row_num, column=20, value=consulta.creado.strftime('%Y-%m-%d %H:%M:%S') if consulta.creado else '')
            ws.cell(row=row_num, column=21, value=consulta.creado_por)
            ws.cell(row=row_num, column=22, value=consulta.situacion_req)
            ws.cell(row=row_num, column=23, value=consulta.modificado.strftime('%Y-%m-%d %H:%M:%S') if consulta.modificado else '')
            ws.cell(row=row_num, column=24, value=consulta.modificado_por)
            ws.cell(row=row_num, column=25, value=consulta.autorizador_1)
            ws.cell(row=row_num, column=26, value=consulta.cargo_1)
            ws.cell(row=row_num, column=27, value=consulta.firma_digital_1)
            ws.cell(row=row_num, column=28, value=consulta.nombre_autorizador_1)
            ws.cell(row=row_num, column=29, value=consulta.autorizador_2)
            ws.cell(row=row_num, column=30, value=consulta.cargo_2)
            ws.cell(row=row_num, column=31, value=consulta.firma_digital_2)
            ws.cell(row=row_num, column=32, value=consulta.nombre_autorizador_2)

        # Create HTTP response
        response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
        response['Content-Disposition'] = 'attachment; filename=consultas.xlsx'

        # Save workbook to response
        wb.save(response)
        return response

    export_to_excel.short_description = "Exportar seleccionados a Excel"

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('consulta', 'user', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('text', 'user__username', 'consulta__title')

@admin.register(PurchaseItem)
class PurchaseItemAdmin(admin.ModelAdmin):
    list_display = ('description', 'consulta', 'quantity', 'unit_price', 'total_price', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('description', 'consulta__title')

@admin.register(DocumentAttachment)
class DocumentAttachmentAdmin(admin.ModelAdmin):
    list_display = ('file', 'consulta', 'uploaded_by', 'uploaded_at')
    list_filter = ('uploaded_at',)
    search_fields = ('file', 'consulta__title', 'uploaded_by__username')

@admin.register(StatusChangeHistory)
class StatusChangeHistoryAdmin(admin.ModelAdmin):
    list_display = ('consulta', 'old_status', 'new_status', 'changed_by', 'changed_at')
    list_filter = ('changed_at', 'old_status', 'new_status')
    search_fields = ('consulta__title', 'changed_by__username', 'notes')
    readonly_fields = ('changed_at',)
    ordering = ('-changed_at',)
