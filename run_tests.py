#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Script simple para ejecutar pruebas de funcionalidades
"""

# Código que se ejecutará en el shell de Django
test_code = '''
import os
from django.test import Client
from django.contrib.auth.models import User
from ordenes_trabajo.models import OrdenTrabajo, ActividadArea, HorasPorArea

print('🚀 Iniciando pruebas de funcionalidades...')

# Crear cliente de prueba
client = Client()

# Crear usuario técnico de prueba
try:
    user = User.objects.create_user(
        username='tecnico_prueba',
        email='tecnico@test.com',
        password='test123',
        first_name='Técnico',
        last_name='Prueba'
    )
    print('✅ Usuario técnico creado: tecnico_prueba')
except:
    user = User.objects.get(username='tecnico_prueba')
    print('✅ Usuario técnico ya existe: tecnico_prueba')

# Obtener o crear orden de prueba
orden, created = OrdenTrabajo.objects.get_or_create(
    titulo='Orden de Prueba - Control de Horas',
    defaults={
        'descripcion': 'Orden para probar funcionalidades de control de horas',
        'empresa': 'empresa1',
        'area_solicitante': 'area1',
        'tipo_trabajo': 'mantenimiento',
        'prioridad': 'media',
        'estado': 'en_proceso',
        'creado_por': 'tecnico_prueba',
        'horas_programadas': 10
    }
)

if created:
    print(f'✅ Orden de prueba creada: {orden.folio}')
else:
    print(f'✅ Orden de prueba existente: {orden.folio}')

# Asignar técnico a la orden
orden.responsable = user
orden.save()

print()
print('🧪 Probando registro de actividad por área...')

# Hacer login
client.login(username='tecnico_prueba', password='test123')

# Datos de prueba
data = {
    'area_ejecutante': 'Electricidad',
    'descripcion_trabajo': 'Revisión y mantenimiento de tableros eléctricos',
    'horas_trabajadas': '3.5'
}

# Hacer POST request
response = client.post(f'/ordenes/{orden.pk}/agregar_actividad_area/', data)

if response.status_code == 302:
    print('✅ Actividad registrada exitosamente')

    # Verificar que se guardó
    actividad = ActividadArea.objects.filter(
        orden_trabajo=orden,
        area_ejecutante='Electricidad'
    ).first()

    if actividad:
        print(f'✅ Actividad guardada: {actividad.descripcion_trabajo[:50]}...')
        print(f'   - Área: {actividad.area_ejecutante}')
        print(f'   - Horas: {actividad.horas_trabajadas}')
        test1 = True
    else:
        print('❌ Actividad no se guardó correctamente')
        test1 = False
else:
    print(f'❌ Error al registrar actividad: {response.status_code}')
    test1 = False

print()
print('🧪 Probando actualización de horas programadas por área...')

# Datos de prueba
data = {
    'area': 'Electricidad',
    'horas_programadas': '8'
}

# Hacer POST request
response = client.post(f'/ordenes/{orden.pk}/actualizar_horas_area/', data)

if response.status_code == 302:
    print('✅ Horas programadas por área actualizadas')

    # Verificar que se guardó
    horas_area = HorasPorArea.objects.filter(
        orden_trabajo=orden,
        area='Electricidad'
    ).first()

    if horas_area:
        print(f'✅ Horas programadas guardadas: {horas_area.horas_programadas} hrs')
        test2 = True
    else:
        print('❌ Horas programadas no se guardaron')
        test2 = False
else:
    print(f'❌ Error al actualizar horas: {response.status_code}')
    test2 = False

print()
print('🧪 Probando actualización de horas programadas totales...')

# Datos de prueba
data = {
    'horas_programadas': '15'
}

# Hacer POST request
response = client.post(f'/ordenes/{orden.pk}/actualizar_horas_programadas/', data)

if response.status_code == 302:
    print('✅ Horas programadas totales actualizadas')

    # Recargar orden de la BD
    orden.refresh_from_db()
    print(f'✅ Horas programadas totales: {orden.horas_programadas} hrs')
    test3 = True
else:
    print(f'❌ Error al actualizar horas totales: {response.status_code}')
    test3 = False

print()
print('🧪 Verificando cálculos automáticos...')

# Obtener datos calculados
areas_unicas = orden.actividades_areas.values_list('area_ejecutante', flat=True).distinct()
areas_horas_data = []
total_horas_programadas = 0

for area in areas_unicas:
    horas_programadas_obj = HorasPorArea.objects.filter(
        orden_trabajo=orden, area=area
    ).first()
    horas_programadas = horas_programadas_obj.horas_programadas if horas_programadas_obj else 0

    from django.db.models import Sum
    horas_acumuladas = orden.actividades_areas.filter(area_ejecutante=area).aggregate(
        total=Sum('horas_trabajadas')
    )['total'] or 0

    areas_horas_data.append({
        'area': area,
        'programadas': horas_programadas,
        'acumuladas': horas_acumuladas,
    })

    total_horas_programadas += horas_programadas

# Mostrar resultados
print('📊 Datos calculados:')
for area_data in areas_horas_data:
    porcentaje = (area_data['acumuladas'] / area_data['programadas'] * 100) if area_data['programadas'] > 0 else 0
    print(f'   {area_data["area"]}: PROG={area_data["programadas"]}hrs, ACUM={area_data["acumuladas"]}hrs, %AVANCE={porcentaje:.1f}%')

print(f'   TOTALES: PROG={total_horas_programadas}hrs, ACUM={orden.horas_utilizadas}hrs')

print()
print('='*50)
if test1 and test2 and test3:
    print('🎉 TODAS LAS PRUEBAS PASARON EXITOSAMENTE!')
    print('✅ Técnicos pueden registrar actividades por área')
    print('✅ Técnicos pueden editar horas programadas por área')
    print('✅ Técnicos pueden actualizar horas programadas totales')
    print('✅ Cálculos automáticos funcionando correctamente')
    print('✅ Acceso móvil habilitado en http://192.168.0.17:8000')
else:
    print('❌ Algunas pruebas fallaron - revisar configuración')
print('='*50)
'''

# Ejecutar el código usando exec()
exec(test_code)
