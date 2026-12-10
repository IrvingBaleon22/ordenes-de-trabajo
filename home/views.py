# -*- encoding: utf-8 -*-
"""
Copyright (c) 2019 - present AppSeed.us
"""

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth import update_session_auth_hash
from .forms import UserProfileForm, CustomPasswordChangeForm

try:
    from consulta.models import Consulta
    from ordenes_trabajo.models import OrdenTrabajo
except ImportError:
    Consulta = None
    OrdenTrabajo = None

# Create your views here.

def index(request):
    # Mostrar mensaje de bienvenida solo una vez por sesión
    if request.user.is_authenticated and not request.session.get('bienvenida_mostrada'):
        messages.success(request, f'¡Bienvenido/a, {request.user.get_full_name() or request.user.username}! Has iniciado sesión correctamente.')
        request.session['bienvenida_mostrada'] = True
    
    if request.user.is_authenticated:
        # Try to use OrdenTrabajo if available, otherwise fallback to Consulta
        if OrdenTrabajo:
            status_filter = request.GET.get('estado', None)
            if status_filter:
                if status_filter == 'total':
                    ordenes = OrdenTrabajo.objects.all()
                elif status_filter == 'pendiente':
                    ordenes = OrdenTrabajo.objects.filter(estado='pendiente')
                elif status_filter == 'en_proceso':
                    ordenes = OrdenTrabajo.objects.filter(estado='en_proceso')
                elif status_filter == 'completada':
                    ordenes = OrdenTrabajo.objects.filter(estado='completada')
                elif status_filter == 'cancelada':
                    ordenes = OrdenTrabajo.objects.filter(estado='cancelada')
                else:
                    ordenes = OrdenTrabajo.objects.all()
            else:
                ordenes = OrdenTrabajo.objects.all()

            total = OrdenTrabajo.objects.count()
            pendientes = OrdenTrabajo.objects.filter(estado='pendiente').count()
            en_proceso = OrdenTrabajo.objects.filter(estado='en_proceso').count()
            completadas = OrdenTrabajo.objects.filter(estado='completada').count()
            canceladas = OrdenTrabajo.objects.filter(estado='cancelada').count()
            
            # Get recent orders
            ordenes_recientes = OrdenTrabajo.objects.all().order_by('-creado')[:10]
            
            # Get orders close to deadline (next 7 days)
            from datetime import timedelta
            from django.utils import timezone
            fecha_limite = timezone.now().date() + timedelta(days=7)
            ordenes_proximas = OrdenTrabajo.objects.filter(
                fecha_limite__lte=fecha_limite,
                estado__in=['pendiente', 'en_proceso']
            ).order_by('fecha_limite')[:5]

            return render(request, 'pages/index.html', {
                'ordenes': ordenes,
                'ordenes_recientes': ordenes_recientes,
                'ordenes_proximas': ordenes_proximas,
                'total': total,
                'pendientes': pendientes,
                'en_proceso': en_proceso,
                'completadas': completadas,
                'canceladas': canceladas,
                'current_filter': status_filter,
                'use_ordenes_trabajo': True
            })
        elif Consulta:
            # Fallback to old Consulta model
            status_filter = request.GET.get('status', None)
            if status_filter:
                if status_filter == 'total':
                    consultas = Consulta.objects.all()
                elif status_filter == 'activas':
                    consultas = Consulta.objects.filter(estado__icontains='activa')
                elif status_filter == 'pendientes':
                    consultas = Consulta.objects.filter(estado__icontains='pendiente')
                elif status_filter == 'completadas':
                    consultas = Consulta.objects.filter(estado__icontains='completada')
                elif status_filter == 'canceladas':
                    consultas = Consulta.objects.filter(estado__icontains='cancelada')
                else:
                    consultas = Consulta.objects.all()
            else:
                consultas = Consulta.objects.all()

            total_consultas = Consulta.objects.count()
            activas = Consulta.objects.filter(estado__icontains='activa').count()
            pendientes = Consulta.objects.filter(estado__icontains='pendiente').count()
            completadas = Consulta.objects.filter(estado__icontains='completada').count()
            canceladas = Consulta.objects.filter(estado__icontains='cancelada').count()

            return render(request, 'pages/index.html', {
                'consultas': consultas,
                'total_consultas': total_consultas,
                'activas': activas,
                'pendientes': pendientes,
                'completadas': completadas,
                'canceladas': canceladas,
                'current_filter': status_filter,
                'use_ordenes_trabajo': False
            })
        else:
            return render(request, 'pages/index.html')
    else:
        return render(request, 'pages/index.html')

def about(request):
    return render(request, 'pages/about.html')

def contact(request):
    return render(request, 'pages/contact.html')

def pricing(request):
    return render(request, 'pages/pricing.html')


@login_required
def profile(request):
    """Vista para gestionar el perfil del usuario"""
    user = request.user

    # Inicializar formularios por defecto
    profile_form = UserProfileForm(instance=user)
    password_form = CustomPasswordChangeForm(user)

    if request.method == 'POST':
        if 'profile_form' in request.POST:
            # Formulario de perfil (nombre, apellido, email)
            profile_form = UserProfileForm(request.POST, instance=user)
            if profile_form.is_valid():
                profile_form.save()
                messages.success(request, 'Perfil actualizado exitosamente.')
                return redirect('home:profile')
        elif 'password_form' in request.POST:
            # Formulario de cambio de contraseña
            password_form = CustomPasswordChangeForm(user, request.POST)
            if password_form.is_valid():
                password_form.save()
                update_session_auth_hash(request, password_form.user)
                messages.success(request, 'Contraseña cambiada exitosamente.')
                return redirect('home:profile')

    # Información adicional del perfil
    user_groups = user.groups.all()
    user_permissions = user.user_permissions.all()

    context = {
        'profile_form': profile_form,
        'password_form': password_form,
        'user_groups': user_groups,
        'user_permissions': user_permissions,
        'is_superuser': user.is_superuser,
        'is_staff': user.is_staff,
        'date_joined': user.date_joined,
        'last_login': user.last_login,
    }

    return render(request, 'pages/profile.html', context)
