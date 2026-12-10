from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.db.models import Q, Sum
from django.http import HttpResponse, HttpResponseForbidden
from django.utils import timezone
from django.core.exceptions import PermissionDenied
from openpyxl import Workbook
from .models import OrdenTrabajo, Repuesto, AdjuntoOrden, HistorialEstado, ActividadOrden, AreaInvolucrada, ActividadArea, HorasPorArea
from .forms import OrdenTrabajoForm, RepuestoForm, AdjuntoOrdenForm, EstadoChangeForm, RevisionForm, ActividadAreaForm, HorasProgramadasForm
from datetime import datetime, timedelta
import json


def puede_acceder_orden(user, orden):
    """
    Verifica si el usuario tiene permiso para acceder a una orden de trabajo.
    Retorna True si:
    - Es administrador (superuser)
    - Es supervisor
    - Es el creador de la orden
    - Es el responsable/técnico asignado
    """
    if user.is_superuser:
        return True
    if user.groups.filter(name='Supervisor').exists():
        return True
    if orden.creado_por == user.username:
        return True
    if orden.responsable == user:
        return True
    return False


def puede_editar_orden(user, orden):
    """
    Verifica si el usuario tiene permiso para EDITAR una orden de trabajo.
    Solo el creador, el responsable o admin pueden editar.
    """
    if user.is_superuser:
        return True
    if orden.creado_por == user.username:
        return True
    if orden.responsable == user:
        return True
    return False


def puede_eliminar_orden(user, orden):
    """
    Verifica si el usuario tiene permiso para ELIMINAR una orden.
    Solo el creador o admin pueden eliminar.
    """
    if user.is_superuser:
        return True
    if orden.creado_por == user.username:
        return True
    return False


def puede_cambiar_estado(user, orden):
    """
    Verifica si el usuario puede cambiar el estado de una orden.
    """
    if user.is_superuser:
        return True
    if user.groups.filter(name='Supervisor').exists():
        return True
    if orden.creado_por == user.username:
        return True
    if orden.responsable == user:
        return True
    return False


@login_required
def orden_trabajo_dashboard(request):
    """Dashboard con estadísticas de órdenes de trabajo"""
    # Verificar roles de usuario
    is_supervisor = request.user.groups.filter(name='Supervisor').exists()
    is_admin = request.user.is_superuser
    is_tecnico = not is_admin and not is_supervisor
    
    # Determinar nombre del rol para显示
    if is_admin:
        rol_display = "Administrador"
        rol_icon = "fas fa-user-shield"
    elif is_supervisor:
        rol_display = "Supervisor"
        rol_icon = "fas fa-user-tie"
    else:
        rol_display = "Técnico"
        rol_icon = "fas fa-user-cog"
    
    # Estadísticas generales
    total = OrdenTrabajo.objects.count()
    pendientes = OrdenTrabajo.objects.filter(estado='pendiente').count()
    en_proceso = OrdenTrabajo.objects.filter(estado='en_proceso').count()
    completadas = OrdenTrabajo.objects.filter(estado='completada').count()
    canceladas = OrdenTrabajo.objects.filter(estado='cancelada').count()
    
    # Órdenes por prioridad
    alta_prioridad = OrdenTrabajo.objects.filter(prioridad='alta', estado__in=['pendiente', 'en_proceso']).count()
    media_prioridad = OrdenTrabajo.objects.filter(prioridad='media', estado__in=['pendiente', 'en_proceso']).count()
    baja_prioridad = OrdenTrabajo.objects.filter(prioridad='baja', estado__in=['pendiente', 'en_proceso']).count()
    
    # Órdenes próximas a vencer (próximos 7 días)
    fecha_limite = timezone.now() + timedelta(days=7)
    ordenes_por_vencer = OrdenTrabajo.objects.filter(
        fecha_limite__lte=fecha_limite,
        estado__in=['pendiente', 'en_proceso']
    ).order_by('fecha_limite')
    
    # Órdenes vencidas
    ordenes_vencidas = OrdenTrabajo.objects.filter(
        fecha_limite__lt=timezone.now(),
        estado__in=['pendiente', 'en_proceso']
    ).count()
    
    # Órdenes pendientes de revisión (para supervisores)
    pendientes_revision = OrdenTrabajo.objects.filter(estado_revision='sin_revisar').count()
    
    # Órdenes recientes (últimas 10)
    ordenes_recientes = OrdenTrabajo.objects.all()[:10]
    
    # NOTIFICACIONES BASADAS EN ROLES
    notificaciones = []
    
    # Notificaciones para supervisores: Nuevas ODTs pendientes de revisión
    if is_supervisor:
        nuevas_odt_pendientes = OrdenTrabajo.objects.filter(
            estado_revision='sin_revisar'
        ).order_by('-creado')[:5]
        
        for odt in nuevas_odt_pendientes:
            notificaciones.append({
                'tipo': 'nueva_odt',
                'titulo': f'Nueva ODT pendiente de revisión',
                'mensaje': f'Folio {odt.folio}: {odt.titulo[:50]}...',
                'url': f'/ordenes/{odt.pk}/revisar/',
                'icono': 'fas fa-clipboard-check',
                'color': 'warning',
                'fecha': odt.creado
            })
    
    # Notificaciones para técnicos: ODTs asignadas a ellos
    if is_tecnico:
        odt_asignadas = OrdenTrabajo.objects.filter(
            responsable=request.user,
            estado__in=['pendiente', 'en_proceso']
        ).order_by('-fecha_limite')[:5]
        
        for odt in odt_asignadas:
            notificaciones.append({
                'tipo': 'odt_asignada',
                'titulo': f'ODT asignada a ti',
                'mensaje': f'Folio {odt.folio}: {odt.titulo[:50]}...',
                'url': f'/ordenes/{odt.pk}/',
                'icono': 'fas fa-user-check',
                'color': 'info',
                'fecha': odt.fecha_limite
            })
    
    # Notificaciones para admins: Cambios de estado en sus ODTs
    if is_admin:
        # ODTs creadas por el admin que han cambiado de estado recientemente
        # Buscar cambios recientes en el historial (últimos 7 días)
        fecha_limite_historial = timezone.now() - timedelta(days=7)
        cambios_recientes = HistorialEstado.objects.filter(
            orden_trabajo__creado_por=request.user.username,
            cambiado_en__gte=fecha_limite_historial
        ).exclude(estado_anterior='').order_by('-cambiado_en')[:10]
        
        for cambio in cambios_recientes:
            notificaciones.append({
                'tipo': 'cambio_estado',
                'titulo': f'Cambio de estado en tu ODT',
                'mensaje': f'Folio {cambio.orden_trabajo.folio}: {cambio.estado_anterior} → {cambio.estado_nuevo}',
                'url': f'/ordenes/{cambio.orden_trabajo.pk}/',
                'icono': 'fas fa-exchange-alt',
                'color': 'success',
                'fecha': cambio.cambiado_en
            })
    
    # Notificaciones generales para todos: ODTs próximas a vencer
    odt_por_vencer_usuario = OrdenTrabajo.objects.filter(
        Q(responsable=request.user) | Q(creado_por=request.user.username),
        fecha_limite__lte=fecha_limite,
        estado__in=['pendiente', 'en_proceso']
    ).order_by('fecha_limite')[:3]
    
    for odt in odt_por_vencer_usuario:
        notificaciones.append({
            'tipo': 'proxima_vencer',
            'titulo': f'ODT próxima a vencer',
            'mensaje': f'Folio {odt.folio}: vence el {odt.fecha_limite.strftime("%d/%m/%Y")}',
            'url': f'/ordenes/{odt.pk}/',
            'icono': 'fas fa-exclamation-triangle',
            'color': 'danger',
            'fecha': odt.fecha_limite
        })
    
    # Ordenar notificaciones por fecha (más recientes primero)
    notificaciones.sort(key=lambda x: x['fecha'], reverse=True)
    
    # Limitar a 10 notificaciones
    notificaciones = notificaciones[:10]
    
    # Órdenes asignadas al técnico actual (para vista de técnico)
    ordenes_asignadas = []
    if is_tecnico:
        ordenes_asignadas = OrdenTrabajo.objects.filter(
            responsable=request.user,
            estado__in=['pendiente', 'en_proceso']
        ).order_by('fecha_limite')[:10]
    
    # Calcular horas trabajadas esta semana (para técnicos)
    horas_semana = 0
    if is_tecnico:
        fecha_inicio_semana = timezone.now() - timedelta(days=timezone.now().weekday())
        horas_semana = ActividadArea.objects.filter(
            tecnico=request.user,
            fecha_registro__gte=fecha_inicio_semana
        ).aggregate(total=Sum('horas_trabajadas'))['total'] or 0
    
    # RENDIMIENTO DE TÉCNICOS (solo para supervisores y admin)
    rendimiento_tecnicos = []
    if is_supervisor or is_admin:
        # Obtener todos los usuarios que son técnicos (no admin, no supervisor)
        tecnicos = User.objects.filter(
            groups__name='Tecnico'
        ).distinct().order_by('username')
        
        for tecnico in tecnicos:
            # Total de ODTs asignadas al técnico
            total_odt = OrdenTrabajo.objects.filter(responsable=tecnico).count()
            
            # ODTs completadas
            completadas_tecnico = OrdenTrabajo.objects.filter(
                responsable=tecnico,
                estado='completada'
            ).count()
            
            # ODTs en proceso
            en_proceso_tecnico = OrdenTrabajo.objects.filter(
                responsable=tecnico,
                estado='en_proceso'
            ).count()
            
            # ODTs pendientes
            pendientes_tecnico = OrdenTrabajo.objects.filter(
                responsable=tecnico,
                estado='pendiente'
            ).count()
            
            # Horas trabajadas en total
            horas_trabajadas = ActividadArea.objects.filter(
                tecnico=tecnico
            ).aggregate(total=Sum('horas_trabajadas'))['total'] or 0
            
            # Horas trabajadas esta semana
            fecha_inicio_semana = timezone.now() - timedelta(days=timezone.now().weekday())
            horas_semana_tecnico = ActividadArea.objects.filter(
                tecnico=tecnico,
                fecha_registro__gte=fecha_inicio_semana
            ).aggregate(total=Sum('horas_trabajadas'))['total'] or 0
            
            # Calcular porcentaje de completado
            porcentaje_completado = 0
            if total_odt > 0:
                porcentaje_completado = round((completadas_tecnico / total_odt) * 100, 1)
            
            rendimiento_tecnicos.append({
                'tecnico': tecnico,
                'total_odt': total_odt,
                'completadas': completadas_tecnico,
                'en_proceso': en_proceso_tecnico,
                'pendientes': pendientes_tecnico,
                'horas_trabajadas': horas_trabajadas,
                'horas_semana': horas_semana_tecnico,
                'porcentaje_completado': porcentaje_completado,
            })
        
        # Ordenar por total de ODTs (mayor a menor)
        rendimiento_tecnicos.sort(key=lambda x: x['total_odt'], reverse=True)
    
    context = {
        'total': total,
        'pendientes': pendientes,
        'en_proceso': en_proceso,
        'completadas': completadas,
        'canceladas': canceladas,
        'alta_prioridad': alta_prioridad,
        'media_prioridad': media_prioridad,
        'baja_prioridad': baja_prioridad,
        'pendientes_revision': pendientes_revision,
        'ordenes_recientes': ordenes_recientes,
        'ordenes_por_vencer': ordenes_por_vencer,
        'ordenes_vencidas': ordenes_vencidas,
        'notificaciones': notificaciones,
        'is_supervisor': is_supervisor,
        'is_admin': is_admin,
        'is_tecnico': is_tecnico,
        'rol_display': rol_display,
        'rol_icon': rol_icon,
        'ordenes_asignadas': ordenes_asignadas,
        'horas_semana': horas_semana,
        'rendimiento_tecnicos': rendimiento_tecnicos,
    }
    return render(request, 'ordenes_trabajo/orden_trabajo_dashboard.html', context)


@login_required
def orden_trabajo_list(request):
    """Lista las órdenes de trabajo con filtros y permisos por rol"""
    # Determinar el rol del usuario
    is_supervisor = request.user.groups.filter(name='Supervisor').exists()
    is_admin = request.user.is_superuser
    is_tecnico = request.user.groups.filter(name='Tecnico').exists()
    is_usuario = request.user.groups.filter(name='Usuario').exists()
    
    # Base queryset según el rol
    if is_admin or is_supervisor:
        # Admin y supervisores ven todas las órdenes
        queryset = OrdenTrabajo.objects.all()
    elif is_usuario:
        # Usuarios solo ven las órdenes que ellos crearon
        queryset = OrdenTrabajo.objects.filter(creado_por=request.user.username)
    elif is_tecnico:
        # Técnicos ven las órdenes que les han sido asignadas o que crearon
        queryset = OrdenTrabajo.objects.filter(
            Q(responsable=request.user) | Q(creado_por=request.user.username)
        )
    else:
        # Por defecto, solo ven sus propias órdenes
        queryset = OrdenTrabajo.objects.filter(creado_por=request.user.username)
    
    # Filtros
    estado_filter = request.GET.get('estado')
    prioridad_filter = request.GET.get('prioridad')
    search = request.GET.get('search')
    
    if estado_filter:
        queryset = queryset.filter(estado=estado_filter)
    
    if prioridad_filter:
        queryset = queryset.filter(prioridad=prioridad_filter)
    
    if search:
        queryset = queryset.filter(
            Q(titulo__icontains=search) |
            Q(descripcion__icontains=search) |
            Q(area_solicitante__icontains=search)
        )
    
    # Estadísticas - según el rol del usuario
    if is_admin or is_supervisor:
        total = OrdenTrabajo.objects.count()
        pendientes = OrdenTrabajo.objects.filter(estado='pendiente').count()
        en_proceso = OrdenTrabajo.objects.filter(estado='en_proceso').count()
        completadas = OrdenTrabajo.objects.filter(estado='completada').count()
        canceladas = OrdenTrabajo.objects.filter(estado='cancelada').count()
    else:
        # Estadísticas solo para las órdenes del técnico
        total = queryset.count()
        pendientes = queryset.filter(estado='pendiente').count()
        en_proceso = queryset.filter(estado='en_proceso').count()
        completadas = queryset.filter(estado='completada').count()
        canceladas = queryset.filter(estado='cancelada').count()
    
    context = {
        'ordenes': queryset,
        'total': total,
        'pendientes': pendientes,
        'en_proceso': en_proceso,
        'completadas': completadas,
        'canceladas': canceladas,
        'estado_filter': estado_filter,
        'prioridad_filter': prioridad_filter,
        'search': search,
        'is_admin': is_admin,
        'is_supervisor': is_supervisor,
        'is_tecnico': is_tecnico,
    }
    return render(request, 'ordenes_trabajo/orden_trabajo_list.html', context)


@login_required
def orden_trabajo_detail(request, pk):
    """Muestra el detalle de una orden de trabajo"""
    orden = get_object_or_404(OrdenTrabajo, pk=pk)
    
    # Verificar acceso - usuarios solo ven sus propias órdenes o los supervisores/admin ven todas
    if not puede_acceder_orden(request.user, orden):
        messages.error(request, 'No tienes permiso para ver esta orden de trabajo.')
        return redirect('ordenes_trabajo:orden_trabajo_list')
    
    repuestos = orden.repuestos.all()
    adjuntos = orden.adjuntos.all()
    historial = orden.historial_estados.all()
    actividades = orden.actividades.all()
    areas_involucradas = orden.areas_involucradas.all()
    actividades_areas = orden.actividades_areas.all()
    
    repuesto_form = RepuestoForm()
    adjunto_form = AdjuntoOrdenForm()
    actividad_area_form = ActividadAreaForm()
    
    # Verificar si el usuario es admin
    is_admin = request.user.is_superuser
    is_supervisor = request.user.groups.filter(name='Supervisor').exists()
    is_tecnico = not is_admin and not is_supervisor
    
    # Lista de áreas para el select
    AREAS_CHOICES = [
        ('Taller Mecánico', 'Taller Mecánico'),
        ('Mantenimiento', 'Mantenimiento'),
        ('Electricidad', 'Electricidad'),
        ('Instrumentación', 'Instrumentación'),
        ('Plomería', 'Plomería'),
        ('Pintura', 'Pintura'),
        ('Soldadura', 'Soldadura'),
        ('Carpintería', 'Carpintería'),
        ('Limpieza', 'Limpieza'),
        ('Seguridad', 'Seguridad'),
        ('Producción', 'Producción'),
        ('Calidad', 'Calidad'),
        ('Otro', 'Otro'),
    ]
    
    # Lista de técnicos (usuarios)
    tecnicos = User.objects.all().order_by('username')
    
    # Calcular datos de horas por área
    areas_horas_data = []
    total_horas_programadas = 0
    
    # Obtener todas las áreas únicas de las actividades
    areas_unicas = orden.actividades_areas.values_list('area_ejecutante', flat=True).distinct()
    
    for area in areas_unicas:
        # Horas programadas para esta área desde la tabla HorasPorArea
        horas_programadas_obj = HorasPorArea.objects.filter(
            orden_trabajo=orden, area=area
        ).first()
        horas_programadas = horas_programadas_obj.horas_programadas if horas_programadas_obj else 0
        
        # Horas acumuladas (suma de todas las actividades en esta área)
        horas_acumuladas = orden.actividades_areas.filter(area_ejecutante=area).aggregate(
            total=Sum('horas_trabajadas')
        )['total'] or 0
        
        areas_horas_data.append({
            'area': area,
            'programadas': horas_programadas,
            'acumuladas': horas_acumuladas,
        })
        
        total_horas_programadas += horas_programadas
    
    context = {
        'orden': orden,
        'repuestos': repuestos,
        'adjuntos': adjuntos,
        'historial': historial,
        'actividades': actividades,
        'areas_involucradas': areas_involucradas,
        'actividades_areas': actividades_areas,
        'areas_choices': AREAS_CHOICES,
        'tecnicos': tecnicos,
        'repuesto_form': repuesto_form,
        'adjunto_form': adjunto_form,
        'actividad_area_form': actividad_area_form,
        'is_admin': is_admin,
        'is_tecnico': is_tecnico,
        'areas_horas_data': areas_horas_data,
        'total_horas_programadas': total_horas_programadas,
    }
    return render(request, 'ordenes_trabajo/orden_trabajo_detail.html', context)


@login_required
def orden_trabajo_create(request):
    """Crea una nueva orden de trabajo"""
    if request.method == 'POST':
        form = OrdenTrabajoForm(request.POST)
        if form.is_valid():
            orden = form.save(commit=False)
            orden.creado_por = request.user.get_full_name() or request.user.username
            orden.save()
            
            # Crear historial inicial
            HistorialEstado.objects.create(
                orden_trabajo=orden,
                estado_anterior='',
                estado_nuevo=orden.estado,
                cambiado_por=request.user,
                notas='Orden de trabajo creada'
            )
            
            messages.success(request, f'Orden de trabajo creada exitosamente. Folio asignado: <strong>{orden.folio}</strong>')
            return redirect('ordenes_trabajo:orden_trabajo_detail', pk=orden.pk)
    else:
        form = OrdenTrabajoForm()
    
    return render(request, 'ordenes_trabajo/orden_trabajo_create.html', {'form': form})


@login_required
def orden_trabajo_edit(request, pk):
    """Edita una orden de trabajo existente"""
    orden = get_object_or_404(OrdenTrabajo, pk=pk)
    
    # Verificar permisos - solo el creador, responsable o admin pueden editar
    if not puede_editar_orden(request.user, orden):
        messages.error(request, 'No tienes permiso para editar esta orden de trabajo.')
        return redirect('ordenes_trabajo:orden_trabajo_list')
    
    # Verificar si el usuario es supervisor (solo puede consultar, no editar)
    is_supervisor = request.user.groups.filter(name='Supervisor').exists()
    # Verificar si el usuario es admin
    is_admin = request.user.is_superuser
    
    if request.method == 'POST':
        # Si es supervisor, no permitir edición
        if is_supervisor:
            messages.error(request, 'Los supervisores solo pueden consultar, no editar.')
            return redirect('ordenes_trabajo:orden_trabajo_detail', pk=orden.pk)
        
        form = OrdenTrabajoForm(request.POST, instance=orden)
        if form.is_valid():
            # Guardar y luego actualizar modificado_por
            orden = form.save()
            orden.modificado_por = request.user.get_full_name() or request.user.username
            orden.save(update_fields=['modificado_por'])
            messages.success(request, f'Orden de trabajo "{orden.titulo}" actualizada exitosamente.')
            return redirect('ordenes_trabajo:orden_trabajo_detail', pk=orden.pk)
        else:
            # Mostrar errores específicos de validación
            for field, errors in form.errors.items():
                for error in errors:
                    field_label = form.fields[field].label if field in form.fields else field
                    messages.error(request, f'{field_label}: {error}')
    else:
        form = OrdenTrabajoForm(instance=orden)
    
    # Calcular horas utilizadas desde actividades
    horas_utilizadas_calculadas = orden.actividades_areas.aggregate(total=Sum('horas_trabajadas'))['total'] or 0
    
    return render(request, 'ordenes_trabajo/orden_trabajo_edit.html', {
        'form': form, 
        'orden': orden,
        'is_supervisor': is_supervisor,
        'is_admin': is_admin,
        'horas_utilizadas_calculadas': horas_utilizadas_calculadas
    })


@login_required
def orden_trabajo_delete(request, pk):
    """Elimina una orden de trabajo"""
    orden = get_object_or_404(OrdenTrabajo, pk=pk)
    
    # Verificar permisos - solo el creador o admin pueden eliminar
    if not puede_eliminar_orden(request.user, orden):
        messages.error(request, 'No tienes permiso para eliminar esta orden de trabajo.')
        return redirect('ordenes_trabajo:orden_trabajo_list')
    
    if request.method == 'POST':
        orden.delete()
        messages.success(request, 'Orden de trabajo eliminada exitosamente.')
        return redirect('ordenes_trabajo:orden_trabajo_list')
    
    return render(request, 'ordenes_trabajo/orden_trabajo_confirm_delete.html', {'orden': orden})


@login_required
def orden_trabajo_update_status(request, pk):
    """Actualiza el estado de una orden de trabajo"""
    orden = get_object_or_404(OrdenTrabajo, pk=pk)
    
    if request.method == 'POST':
        form = EstadoChangeForm(request.POST)
        if form.is_valid():
            nuevo_estado = form.cleaned_data['nuevo_estado']
            notas = form.cleaned_data.get('notas', '')
            
            estado_anterior = orden.estado
            orden.estado = nuevo_estado
            orden.save()
            
            # Crear historial de cambio de estado
            HistorialEstado.objects.create(
                orden_trabajo=orden,
                estado_anterior=estado_anterior,
                estado_nuevo=nuevo_estado,
                cambiado_por=request.user,
                notas=notas
            )
            
            messages.success(request, f'Estado de orden actualizado a "{orden.get_estado_display()}"')
            return redirect('ordenes_trabajo:orden_trabajo_detail', pk=orden.pk)
    else:
        form = EstadoChangeForm(initial={'nuevo_estado': orden.estado})
    
    return render(request, 'ordenes_trabajo/orden_trabajo_update_status.html', {
        'form': form,
        'orden': orden
    })


@login_required
def orden_trabajo_revisar(request, pk):
    """Vista para que el supervisor revise y apruebe/redirija/cancele la ODT"""
    orden = get_object_or_404(OrdenTrabajo, pk=pk)
    
    if request.method == 'POST':
        form = RevisionForm(request.POST)
        if form.is_valid():
            accion = form.cleaned_data['accion']
            area_redirigida = form.cleaned_data.get('area_redirigida', '')
            motivo = form.cleaned_data.get('motivo', '')
            
            orden.estado_revision = accion
            orden.revisado_por = request.user.get_full_name() or request.user.username
            orden.fecha_revision = timezone.now()
            
            if accion == 'redirigida':
                orden.area_redirigida = area_redirigida
                orden.motivo_redireccion = motivo
            elif accion == 'cancelada':
                orden.motivo_redireccion = motivo
                orden.estado = 'cancelada'
            
            orden.save()
            
            # Crear historial
            HistorialEstado.objects.create(
                orden_trabajo=orden,
                estado_anterior='sin_revisar',
                estado_nuevo=accion,
                cambiado_por=request.user,
                notas=f'Revisión: {accion}. Motivo: {motivo}'
            )
            
            messages.success(request, f'Orden revisada. Estado: {orden.get_estado_revision_display()}')
            return redirect('ordenes_trabajo:orden_trabajo_detail', pk=orden.pk)
    else:
        form = RevisionForm()
    
    return render(request, 'ordenes_trabajo/orden_trabajo_revisar.html', {
        'form': form,
        'orden': orden
    })


@login_required
def ordenes_pendientes_revision(request):
    """Lista todas las órdenes pendientes de revisión"""
    ordenes = OrdenTrabajo.objects.filter(estado_revision='sin_revisar')
    return render(request, 'ordenes_trabajo/orden_trabajo_list.html', {
        'ordenes': ordenes,
        'titulo': 'Órdenes Pendientes de Revisión'
    })


@login_required
def agregar_repuesto(request, pk):
    """Agrega un repuesto a una orden de trabajo"""
    orden = get_object_or_404(OrdenTrabajo, pk=pk)
    
    if request.method == 'POST':
        form = RepuestoForm(request.POST)
        if form.is_valid():
            repuesto = form.save(commit=False)
            repuesto.orden_trabajo = orden
            repuesto.save()
            messages.success(request, 'Repuesto agregado exitosamente.')
    
    return redirect('ordenes_trabajo:orden_trabajo_detail', pk=orden.pk)


@login_required
def eliminar_repuesto(request, pk, repuesto_id):
    """Elimina un repuesto de una orden de trabajo"""
    orden = get_object_or_404(OrdenTrabajo, pk=pk)
    repuesto = get_object_or_404(Repuesto, pk=repuesto_id, orden_trabajo=orden)
    
    repuesto.delete()
    messages.success(request, 'Repuesto eliminado.')
    
    return redirect('ordenes_trabajo:orden_trabajo_detail', pk=orden.pk)


@login_required
def agregar_adjunto(request, pk):
    """Agrega un archivo adjunto a una orden de trabajo"""
    orden = get_object_or_404(OrdenTrabajo, pk=pk)
    
    if request.method == 'POST':
        form = AdjuntoOrdenForm(request.POST, request.FILES)
        if form.is_valid():
            adjunto = form.save(commit=False)
            adjunto.orden_trabajo = orden
            adjunto.subido_por = request.user
            adjunto.save()
            messages.success(request, 'Archivo adjuntado exitosamente.')
    
    return redirect('ordenes_trabajo:orden_trabajo_detail', pk=orden.pk)


@login_required
def eliminar_adjunto(request, pk, adjunto_id):
    """Elimina un adjunto de una orden de trabajo"""
    orden = get_object_or_404(OrdenTrabajo, pk=pk)
    adjunto = get_object_or_404(AdjuntoOrden, pk=adjunto_id, orden_trabajo=orden)
    
    # Eliminar el archivo físico
    if adjunto.archivo:
        adjunto.archivo.delete()
    
    adjunto.delete()
    messages.success(request, 'Adjunto eliminado.')
    
    return redirect('ordenes_trabajo:orden_trabajo_detail', pk=orden.pk)


@login_required
def orden_trabajo_export_excel(request):
    """Exporta todas las órdenes de trabajo a Excel - Solo admins pueden exportar"""
    # Solo administradores pueden exportar datos
    if not request.user.is_superuser:
        messages.error(request, "No tienes permiso para exportar datos. Solo administradores pueden realizar esta acción.")
        return redirect('ordenes_trabajo:orden_trabajo_dashboard')
    
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Órdenes de Trabajo"
    
    # Encabezados
    headers = ['Folio', 'Título', 'Empresa', 'Área Solicitante', 'Prioridad', 'Estado', 
               'Fecha Inicio', 'Fecha Límite', 'Técnico Asignado', 'Creado Por', 'Creado']
    sheet.append(headers)
    
    # Datos
    ordenes = OrdenTrabajo.objects.all()
    for orden in ordenes:
        sheet.append([
            orden.folio,
            orden.titulo,
            orden.get_empresa_display() if orden.empresa else '',
            orden.get_area_solicitante_display() if orden.area_solicitante else '',
            orden.get_prioridad_display(),
            orden.get_estado_display(),
            orden.fecha_inicio.strftime('%Y-%m-%d %H:%M') if orden.fecha_inicio else '',
            orden.fecha_limite.strftime('%Y-%m-%d %H:%M') if orden.fecha_limite else '',
            orden.responsable.username if orden.responsable else '',
            orden.creado_por,
            orden.creado.strftime('%Y-%m-%d %H:%M') if orden.creado else '',
        ])
    
    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )
    response['Content-Disposition'] = 'attachment; filename=ordenes_trabajo.xlsx'
    workbook.save(response)
    
    return response


@login_required
def temporizador_iniciar(request, pk):
    """Inicia el temporizador de una orden de trabajo"""
    orden = get_object_or_404(OrdenTrabajo, pk=pk)
    
    if orden.temporizador_estado != OrdenTrabajo.TEMPORIZADOR_EN_MARCHA:
        orden.temporizador_estado = OrdenTrabajo.TEMPORIZADOR_EN_MARCHA
        orden.temporizador_inicio = timezone.now()
        orden.save()
        messages.success(request, 'Temporizador iniciado.')
    
    return redirect('ordenes_trabajo:orden_trabajo_detail', pk=orden.pk)


@login_required
def temporizador_pausar(request, pk):
    """Pausa el temporizador de una orden de trabajo"""
    orden = get_object_or_404(OrdenTrabajo, pk=pk)
    
    if orden.temporizador_estado == OrdenTrabajo.TEMPORIZADOR_EN_MARCHA and orden.temporizador_inicio:
        # Calcular tiempo transcurrido
        tiempo_transcurrido = (timezone.now() - orden.temporizador_inicio).seconds
        orden.temporizador_acumulado += tiempo_transcurrido
        orden.temporizador_estado = OrdenTrabajo.TEMPORIZADOR_PAUSADO
        orden.temporizador_inicio = None
        orden.save()
        messages.success(request, 'Temporizador pausado.')
    
    return redirect('ordenes_trabajo:orden_trabajo_detail', pk=orden.pk)


@login_required
def temporizador_detener(request, pk):
    """Detiene el temporizador de una orden de trabajo"""
    orden = get_object_or_404(OrdenTrabajo, pk=pk)
    
    if orden.temporizador_estado == OrdenTrabajo.TEMPORIZADOR_EN_MARCHA and orden.temporizador_inicio:
        # Calcular tiempo transcurrido final
        tiempo_transcurrido = (timezone.now() - orden.temporizador_inicio).seconds
        orden.temporizador_acumulado += tiempo_transcurrido
    
    # Convertir segundos acumulados a horas
    horas_decimal = orden.temporizador_acumulado / 3600
    
    orden.temporizador_estado = OrdenTrabajo.TEMPORIZADOR_DETENIDO
    orden.temporizador_inicio = None
    orden.horas_utilizadas = round(horas_decimal, 2)
    orden.temporizador_acumulado = 0
    orden.save()
    
    messages.success(request, f'Temporizador detenido. Horas registradas: {orden.horas_utilizadas}')
    
    return redirect('ordenes_trabajo:orden_trabajo_detail', pk=orden.pk)


@login_required
def guardar_horas(request, pk):
    """Guarda las horas utilizadas de una orden de trabajo"""
    orden = get_object_or_404(OrdenTrabajo, pk=pk)
    
    if request.method == 'POST':
        horas = request.POST.get('horas_utilizadas')
        try:
            orden.horas_utilizadas = float(horas)
            orden.save()
            messages.success(request, 'Horas guardadas exitosamente.')
        except ValueError:
            messages.error(request, 'Valor de horas inválido.')
    
    return redirect('ordenes_trabajo:orden_trabajo_detail', pk=orden.pk)


@login_required
def agregar_actividad(request, pk):
    """Agrega una actividad a una orden de trabajo"""
    orden = get_object_or_404(OrdenTrabajo, pk=pk)
    
    if request.method == 'POST':
        descripcion = request.POST.get('descripcion')
        if descripcion:
            ActividadOrden.objects.create(
                orden_trabajo=orden,
                descripcion=descripcion,
                realizado_por=request.user
            )
            messages.success(request, 'Actividad registrada.')
    
    return redirect('ordenes_trabajo:orden_trabajo_detail', pk=orden.pk)


@login_required
def agregar_area_involucrada(request, pk):
    """Agrega un área involucrada a una orden de trabajo"""
    orden = get_object_or_404(OrdenTrabajo, pk=pk)
    
    if request.method == 'POST':
        area = request.POST.get('area')
        if area:
            AreaInvolucrada.objects.create(
                orden_trabajo=orden,
                area=area
            )
            messages.success(request, 'Área involucrada agregada.')
    
    return redirect('ordenes_trabajo:orden_trabajo_detail', pk=orden.pk)


@login_required
def eliminar_area_involucrada(request, pk, area_id):
    """Elimina un área involucrada de una orden de trabajo"""
    orden = get_object_or_404(OrdenTrabajo, pk=pk)
    area = get_object_or_404(AreaInvolucrada, pk=area_id, orden_trabajo=orden)
    
    area.delete()
    messages.success(request, 'Área involucrada eliminada.')
    
    return redirect('ordenes_trabajo:orden_trabajo_detail', pk=orden.pk)


@login_required
def agregar_actividad_area(request, pk):
    """Agrega una actividad por área (trabajo realizado por un técnico específico)"""
    orden = get_object_or_404(OrdenTrabajo, pk=pk)
    
    if request.method == 'POST':
        form = ActividadAreaForm(request.POST)
        if form.is_valid():
            actividad = form.save(commit=False)
            actividad.orden_trabajo = orden
            actividad.tecnico = request.user  # El técnico actual es quien registra
            actividad.save()
            
            # Actualizar las horas utilizadas en la orden
            _actualizar_horas_orden(orden)
            
            messages.success(request, 'Trabajo registrado exitosamente.')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{error}')
    
    return redirect('ordenes_trabajo:orden_trabajo_detail', pk=orden.pk)


@login_required
def editar_actividad_area(request, pk, actividad_id):
    """Edita una actividad por área"""
    orden = get_object_or_404(OrdenTrabajo, pk=pk)
    actividad = get_object_or_404(ActividadArea, pk=actividad_id, orden_trabajo=orden)
    
    # Verificar que el usuario sea el técnico que registró la actividad o sea supervisor
    is_supervisor = request.user.groups.filter(name='Supervisor').exists()
    if actividad.tecnico != request.user and not is_supervisor and not request.user.is_superuser:
        messages.error(request, 'No tienes permiso para editar esta actividad.')
        return redirect('ordenes_trabajo:orden_trabajo_detail', pk=orden.pk)
    
    if request.method == 'POST':
        form = ActividadAreaForm(request.POST, instance=actividad)
        if form.is_valid():
            form.save()
            
            # Actualizar las horas utilizadas en la orden
            _actualizar_horas_orden(orden)
            
            messages.success(request, 'Trabajo actualizado exitosamente.')
            return redirect('ordenes_trabajo:orden_trabajo_detail', pk=orden.pk)
    else:
        form = ActividadAreaForm(instance=actividad)
    
    return render(request, 'ordenes_trabajo/orden_trabajo_editar_actividad_area.html', {
        'form': form,
        'orden': orden,
        'actividad': actividad
    })


@login_required
def eliminar_actividad_area(request, pk, actividad_id):
    """Elimina una actividad por área"""
    orden = get_object_or_404(OrdenTrabajo, pk=pk)
    actividad = get_object_or_404(ActividadArea, pk=actividad_id, orden_trabajo=orden)
    
    # Verificar que el usuario sea el técnico que registró la actividad o sea supervisor
    is_supervisor = request.user.groups.filter(name='Supervisor').exists()
    if actividad.tecnico != request.user and not is_supervisor and not request.user.is_superuser:
        messages.error(request, 'No tienes permiso para eliminar esta actividad.')
        return redirect('ordenes_trabajo:orden_trabajo_detail', pk=orden.pk)
    
    actividad.delete()
    
    # Actualizar las horas utilizadas en la orden
    _actualizar_horas_orden(orden)
    
    messages.success(request, 'Trabajo eliminado exitosamente.')
    
    return redirect('ordenes_trabajo:orden_trabajo_detail', pk=orden.pk)


def _actualizar_horas_orden(orden):
    """Función auxiliar para actualizar las horas utilizadas de una orden basándose en las actividades por área"""
    total_horas = orden.actividades_areas.aggregate(total=Sum('horas_trabajadas'))['total'] or 0
    orden.horas_utilizadas = total_horas
    orden.save(update_fields=['horas_utilizadas'])


@login_required
def actualizar_datos_tecnico(request, pk):
    """Actualiza los datos del técnico: responsable, equipo, área ejecutante y descripción del trabajo"""
    orden = get_object_or_404(OrdenTrabajo, pk=pk)
    
    if request.method == 'POST':
        responsable_id = request.POST.get('responsable', '')
        equipo = request.POST.get('equipo', '')
        area_ejecutante = request.POST.get('area_ejecutante', '')
        descripcion_trabajo = request.POST.get('descripcion_trabajo', '')
        
        # Buscar el usuario por ID
        if responsable_id:
            try:
                responsable = User.objects.get(id=responsable_id)
                orden.responsable = responsable
            except User.DoesNotExist:
                pass
        
        orden.equipo = equipo
        orden.area_ejecutante = area_ejecutante
        orden.descripcion_trabajo = descripcion_trabajo
        orden.save(update_fields=['responsable', 'equipo', 'area_ejecutante', 'descripcion_trabajo'])
        
        messages.success(request, 'Datos actualizados exitosamente.')
    
    return redirect('ordenes_trabajo:orden_trabajo_detail', pk=orden.pk)


@login_required
def actualizar_horas_programadas(request, pk):
    """Vista para que técnicos y supervisores puedan actualizar horas programadas"""
    orden = get_object_or_404(OrdenTrabajo, pk=pk)
    
    # Permitir que el técnico asignado, el creador o supervisores/admin puedan actualizar horas programadas
    is_tecnico_asignado = orden.responsable == request.user
    is_creador = orden.creado_por == request.user.username
    is_supervisor = request.user.groups.filter(name='Supervisor').exists()
    is_admin = request.user.is_superuser
    
    if not (is_tecnico_asignado or is_creador or is_supervisor or is_admin):
        messages.error(request, 'No tienes permiso para actualizar las horas programadas.')
        return redirect('ordenes_trabajo:orden_trabajo_detail', pk=orden.pk)
    
    if request.method == 'POST':
        form = HorasProgramadasForm(request.POST, instance=orden)
        if form.is_valid():
            form.save()
            messages.success(request, f'Horas programadas actualizadas a {orden.horas_programadas} horas.')
            return redirect('ordenes_trabajo:orden_trabajo_detail', pk=orden.pk)
    else:
        form = HorasProgramadasForm(instance=orden)
    
    return render(request, 'ordenes_trabajo/orden_trabajo_horas_programadas.html', {
        'form': form,
        'orden': orden
    })


@login_required
def actualizar_horas_area(request, pk):
    """Actualiza las horas programadas para un área específica"""
    orden = get_object_or_404(OrdenTrabajo, pk=pk)
    
    if request.method == 'POST':
        area = request.POST.get('area')
        horas_programadas = request.POST.get('horas_programadas')
        
        if area and horas_programadas:
            try:
                horas_programadas = float(horas_programadas)
                
                # Guardar o actualizar las horas programadas por área
                HorasPorArea.objects.update_or_create(
                    orden_trabajo=orden,
                    area=area,
                    defaults={'horas_programadas': horas_programadas}
                )
                
                messages.success(request, f'Horas programadas para {area} actualizadas a {horas_programadas} horas.')
            except ValueError:
                messages.error(request, 'Valor de horas inválido.')
    
    return redirect('ordenes_trabajo:orden_trabajo_detail', pk=orden.pk)




















































