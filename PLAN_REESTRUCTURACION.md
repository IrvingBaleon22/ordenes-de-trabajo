# PLAN DE REESTRUCTURACIÓN: SISTEMA DE ÓRDENES DE TRABAJO

## Información Recopilada

### Estructura Actual del Proyecto:
- **Framework**: Django 4.2.8
- **Apps actuales**: home, consulta, llegadas, articulos
- **Base de datos**: SQLite3 (desarrollo) / PostgreSQL (producción)
- **Frontend**: Bootstrap 4.6 + Font Awesome

### Campos Solicitados para Orden de Trabajo:
1. Título/Descripción
2. Área/Departamento solicitante
3. Prioridad (alta, media, baja)
4. Estado (pendiente, en proceso, completada, cancelada)
5. Fecha de inicio y fecha límite
6. Responsable/Técnico asignado
7. Tipo de trabajo
8. Notas/Observaciones
9. Repuestos utilizados
10. Archivos adjuntos (fotos, informes)

---

## Plan de Reestructuración

### Fase 1: Nueva App "ordenes_trabajo"
Crear una nueva app que gestione las órdenes de trabajo.

**Modelos a crear:**
1. **OrdenTrabajo** - Modelo principal
   - titulo (CharField)
   - descripcion (TextField)
   - area_solicitante (CharField)
   - prioridad (ChoiceField: alta, media, baja)
   - estado (ChoiceField: pendiente, en_proceso, completada, cancelada)
   - fecha_inicio (DateTimeField)
   - fecha_limite (DateTimeField)
   - responsable (ForeignKey User)
   - tipo_trabajo (CharField)
   - notas (TextField)
   - creado_por (CharField)
   - modificado_por (CharField)
   - creado (DateTimeField auto_now_add)
   - modificado (DateTimeField auto_now)

2. **Repuesto** - Repuestos utilizados (similar a PurchaseItem)
   - orden_trabajo (ForeignKey)
   - descripcion (CharField)
   - cantidad (PositiveIntegerField)
   - costo (DecimalField)

3. **AdjuntoOrden** - Archivos adjuntos
   - orden_trabajo (ForeignKey)
   - archivo (FileField)
   - subido_por (ForeignKey User)
   - subido_en (DateTimeField)

4. **HistorialEstado** - Historial de cambios de estado
   - orden_trabajo (ForeignKey)
   - estado_anterior (CharField)
   - estado_nuevo (CharField)
   - cambiado_por (ForeignKey User)
   - cambiado_en (DateTimeField)
   - notas (TextField)

### Fase 2: Modificar App "consulta"
- Renombrar a "mantenimiento" o eliminar si no se necesita
- Opcional: mantener como historial

### Fase 3: Modificar App "llegadas"
- Adaptar para registrar llegada de repuestos a almacenes

### Fase 4: Modificar App "articulos"
- Mantener como catálogo de repuestos/artículos para mantenimiento

### Fase 5: Actualizar Vistas
- orden_trabajo_list
- orden_trabajo_detail
- orden_trabajo_create
- orden_trabajo_edit
- orden_trabajo_delete
- orden_trabajo_update_status
- agregar_repuesto
- agregar_adjunto

### Fase 6: Actualizar Plantillas
- Crear nuevas plantillas en ordenes_trabajo/templates/
- Actualizar navegación en base.html

### Fase 7: Actualizar URLs
- Agregar rutas para la nueva app
- Actualizar navegación

### Fase 8: Actualizar Admin
- Registrar nuevos modelos en admin.py
- Agregar funcionalidades de exportación

---

## Archivos a Modificar/Crear

### Nuevos archivos a crear:
- ordenes_trabajo/__init__.py
- ordenes_trabajo/apps.py
- ordenes_trabajo/models.py
- ordenes_trabajo/views.py
- ordenes_trabajo/forms.py
- ordenes_trabajo/admin.py
- ordenes_trabajo/urls.py
- ordenes_trabajo/migrations/__init__.py
- ordenes_trabajo/templates/ordenes_trabajo/*.html

### Archivos a modificar:
- core/settings.py (agregar nueva app)
- core/urls.py (agregar rutas)
- templates/layouts/base.html (menú de navegación)
- templates/pages/index.html (dashboard)
- TODO.md (actualizar tareas)

---

## Pasos de Implementación

1. ✅ Crear nueva app "ordenes_trabajo"
2. ✅ Definir modelos en models.py
3. ✅ Crear formularios en forms.py
4. ✅ Crear vistas en views.py
5. ✅ Definir URLs en urls.py
6. ✅ Registrar en admin.py
7. ✅ Crear plantillas HTML
8. ✅ Actualizar configuración del proyecto
9. ✅ Ejecutar migraciones
10. ✅ Probar el sistema

