from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.template.loader import get_template
from ordenes_trabajo.models import OrdenTrabajo, ActividadArea
from xhtml2pdf import pisa
from io import BytesIO
from django.db.models import Q
from datetime import datetime


@login_required
def cronograma_list(request):
    """Vista para mostrar el cronograma de actividades"""
    # Obtener todas las ODTs con sus actividades
    ordenes = OrdenTrabajo.objects.filter(
        estado__in=['pendiente', 'en_proceso']
    ).select_related('responsable').prefetch_related('actividades_areas').order_by('fecha_limite')
    
    # Filtros
    search = request.GET.get('search', '')
    empresa = request.GET.get('empresa', '')
    estado = request.GET.get('estado', '')
    
    if search:
        ordenes = ordenes.filter(
            Q(folio__icontains=search) | 
            Q(titulo__icontains=search) |
            Q(equipo__icontains=search)
        )
    
    if empresa:
        ordenes = ordenes.filter(empresa=empresa)
    
    if estado:
        ordenes = ordenes.filter(estado=estado)
    
    # Calcular horas para cada ODT
    for orden in ordenes:
        # Horas programadas de la ODT
        orden.horas_programadas = orden.horas_programadas or 0
        # Horas utilizadas = suma de horas de actividades por área
        orden.horas_utilizadas = sum(
            act.horas_trabajadas for act in orden.actividades_areas.all()
        )
    
    # Calcular totales
    total_programadas = sum(o.horas_programadas for o in ordenes)
    total_utilizadas = sum(o.horas_utilizadas for o in ordenes)
    
    context = {
        'ordenes': ordenes,
        'search': search,
        'empresa_filter': empresa,
        'estado_filter': estado,
        'total_programadas': total_programadas,
        'total_utilizadas': total_utilizadas,
    }
    
    return render(request, 'cronograma/cronograma_list.html', context)


@login_required
def cronograma_detail(request, pk):
    """Vista de detalle de una ODT en el cronograma"""
    orden = get_object_or_404(
        OrdenTrabajo.objects.select_related('responsable', 'supervisor')
        .prefetch_related('actividades_areas', 'areas_involucradas'), 
        pk=pk
    )
    
    # Obtener actividades por área
    actividades = orden.actividades_areas.all()
    
    # Agrupar por área
    actividades_por_area = {}
    horas_por_area = {}
    for act in actividades:
        if act.area_ejecutante not in actividades_por_area:
            actividades_por_area[act.area_ejecutante] = []
            horas_por_area[act.area_ejecutante] = 0
        actividades_por_area[act.area_ejecutante].append(act)
        horas_por_area[act.area_ejecutante] += act.horas_trabajadas
    
    # Calcular horas
    horas_programadas = orden.horas_programadas or 0
    horas_utilizadas = sum(act.horas_trabajadas for act in actividades)
    
    # Calcular porcentaje de avance
    if horas_programadas > 0:
        porcentaje = (horas_utilizadas / horas_programadas) * 100
    else:
        porcentaje = 0
    
    context = {
        'orden': orden,
        'actividades': actividades,
        'actividades_por_area': actividades_por_area,
        'horas_por_area': horas_por_area,
        'horas_programadas': horas_programadas,
        'horas_utilizadas': horas_utilizadas,
        'porcentaje_avance': min(porcentaje, 100),
    }
    
    return render(request, 'cronograma/cronograma_detail.html', context)


@login_required
def generar_pdf_entrega(request, pk):
    """Genera el PDF de entrega de la ODT"""
    orden = get_object_or_404(
        OrdenTrabajo.objects.select_related('responsable', 'supervisor')
        .prefetch_related('actividades_areas', 'areas_involucradas'), 
        pk=pk
    )
    
    # Obtener actividades
    actividades = orden.actividades_areas.all()
    areas_involucradas = orden.areas_involucradas.all()
    
    # Agrupar por área
    actividades_por_area = {}
    for act in actividades:
        if act.area_ejecutante not in actividades_por_area:
            actividades_por_area[act.area_ejecutante] = []
        actividades_por_area[act.area_ejecutante].append(act)
    
    # Calcular horas
    horas_programadas = float(orden.horas_programadas or 0)
    horas_utilizadas = sum(float(act.horas_trabajadas) for act in actividades)
    
    # Calcular porcentaje
    if horas_programadas > 0:
        porcentaje = (horas_utilizadas / horas_programadas) * 100
    else:
        porcentaje = 0
    
    # Calcular horas acumuladas por área y avance por área
    horas_por_area = {}
    avance_por_area = {}
    for area, acts in actividades_por_area.items():
        horas_por_area[area] = sum(float(a.horas_trabajadas) for a in acts)
        # Calcular avance por área
        if horas_programadas > 0:
            avance_por_area[area] = (horas_por_area[area] / horas_programadas) * 100
        else:
            avance_por_area[area] = 0
    
    context = {
        'orden': orden,
        'actividades_por_area': actividades_por_area,
        'areas_involucradas': areas_involucradas,
        'horas_programadas': horas_programadas,
        'horas_utilizadas': horas_utilizadas,
        'porcentaje_avance': min(porcentaje, 100),
        'horas_por_area': horas_por_area,
        'avance_por_area': avance_por_area,
        'fecha_actual': datetime.now().strftime('%d/%m/%Y'),
    }
    
    # Renderizar template
    template = get_template('cronograma/pdf_entrega.html')
    html = template.render(context)
    
    # Crear PDF
    result = BytesIO()
    pisa_status = pisa.CreatePDF(html, dest=result)
    
    if pisa_status.err:
        return HttpResponse('Error al generar PDF', status=500)
    
    # Devolver respuesta
    response = HttpResponse(result.getvalue(), content_type='application/pdf')
    filename = f"Entrega_ODT_{orden.folio}.pdf"
    response['Content-Disposition'] = f'attachment; filename="{filename}"'
    
    return response

