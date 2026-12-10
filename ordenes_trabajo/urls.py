from django.urls import path
from . import views

app_name = 'ordenes_trabajo'

urlpatterns = [
    # Lista y dashboard
    path('', views.orden_trabajo_list, name='orden_trabajo_list'),
    path('dashboard/', views.orden_trabajo_dashboard, name='orden_trabajo_dashboard'),
    
    # CRUD básico
    path('create/', views.orden_trabajo_create, name='orden_trabajo_create'),
    path('<int:pk>/', views.orden_trabajo_detail, name='orden_trabajo_detail'),
    path('<int:pk>/edit/', views.orden_trabajo_edit, name='orden_trabajo_edit'),
    path('<int:pk>/delete/', views.orden_trabajo_delete, name='orden_trabajo_delete'),
    
    # Estado
    path('<int:pk>/update_status/', views.orden_trabajo_update_status, name='orden_trabajo_update_status'),
    
    # Revisión de supervisor
    path('<int:pk>/revisar/', views.orden_trabajo_revisar, name='orden_trabajo_revisar'),
    path('revision/', views.ordenes_pendientes_revision, name='ordenes_pendientes_revision'),
    
    # Repuestos
    path('<int:pk>/agregar_repuesto/', views.agregar_repuesto, name='agregar_repuesto'),
    path('<int:pk>/eliminar_repuesto/<int:repuesto_id>/', views.eliminar_repuesto, name='eliminar_repuesto'),
    
    # Adjuntos
    path('<int:pk>/agregar_adjunto/', views.agregar_adjunto, name='agregar_adjunto'),
    path('<int:pk>/eliminar_adjunto/<int:adjunto_id>/', views.eliminar_adjunto, name='eliminar_adjunto'),
    
    # Exportar
    path('export/excel/', views.orden_trabajo_export_excel, name='orden_trabajo_export_excel'),
    
    # Temporizador
    path('<int:pk>/temporizador/iniciar/', views.temporizador_iniciar, name='temporizador_iniciar'),
    path('<int:pk>/temporizador/pausar/', views.temporizador_pausar, name='temporizador_pausar'),
    path('<int:pk>/temporizador/detener/', views.temporizador_detener, name='temporizador_detener'),
    
    # Horas y Actividades
    path('<int:pk>/guardar_horas/', views.guardar_horas, name='guardar_horas'),
    path('<int:pk>/agregar_actividad/', views.agregar_actividad, name='agregar_actividad'),
    
    # Áreas Involucradas
    path('<int:pk>/agregar_area/', views.agregar_area_involucrada, name='agregar_area_involucrada'),
    path('<int:pk>/eliminar_area/<int:area_id>/', views.eliminar_area_involucrada, name='eliminar_area_involucrada'),
    
    # Actividades por Área (Trabajo por Técnico)
    path('<int:pk>/agregar_actividad_area/', views.agregar_actividad_area, name='agregar_actividad_area'),
    path('<int:pk>/editar_actividad_area/<int:actividad_id>/', views.editar_actividad_area, name='editar_actividad_area'),
    path('<int:pk>/eliminar_actividad_area/<int:actividad_id>/', views.eliminar_actividad_area, name='eliminar_actividad_area'),
    
    # Actualizar datos del técnico (Equipo, Área, Descripción del Trabajo)
    path('<int:pk>/actualizar_datos_tecnico/', views.actualizar_datos_tecnico, name='actualizar_datos_tecnico'),
    
    # Horas programadas
    path('<int:pk>/actualizar_horas_programadas/', views.actualizar_horas_programadas, name='actualizar_horas_programadas'),
    path('<int:pk>/actualizar_horas_area/', views.actualizar_horas_area, name='actualizar_horas_area'),
]

