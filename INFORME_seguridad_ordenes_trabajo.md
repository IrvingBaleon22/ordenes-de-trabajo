# INFORME DE SEGURIDAD - Sistema de Órdenes de Trabajo

## Resumen Ejecutivo

Se realizó un análisis de seguridad del sistema de órdenes de trabajo (ordenes_trabajo). Se identificaron **vulnerabilidades críticas** que podrían permitir a usuarios no autorizados acceder, modificar o eliminar datos sensibles.

---

## VULNERABILIDADES ENCONTRADAS

### 🔴 CRÍTICA - Broken Access Control (IDOR)

**Descripción**: El sistema no verifica la propiedad de las órdenes de trabajo. Cualquier usuario autenticado puede acceder, modificar o eliminar cualquier orden del sistema.

**Ubicación**: `ordenes_trabajo/views.py`

**Vistas afectadas**:
- `orden_trabajo_detail(request, pk)` - Cualquier usuario puede ver cualquier orden
- `orden_trabajo_edit(request, pk)` - Cualquier usuario puede editar cualquier orden
- `orden_trabajo_delete(request, pk)` - Cualquier usuario puede eliminar cualquier orden
- `orden_trabajo_update_status(request, pk)` - Cualquier usuario puede cambiar el estado
- `agregar_repuesto(request, pk)` - Cualquier usuario puede agregar repuestos
- `eliminar_repuesto(request, pk, repuesto_id)` - Cualquier usuario puede eliminar repuestos
- `agregar_adjunto(request, pk)` - Cualquier usuario puede agregar archivos
- `eliminar_adjunto(request, pk, adjunto_id)` - Cualquier usuario puede eliminar archivos
- `agregar_actividad(request, pk)` - Cualquier usuario puede agregar actividades
- `agregar_area_involucrada(request, pk)` - Cualquier usuario puede agregar áreas
- `eliminar_area_involucrada(request, pk, area_id)` - Cualquier usuario puede eliminar áreas
- `agregar_actividad_area(request, pk)` - Cualquier usuario puede agregar trabajo
- `editar_actividad_area(request, pk, actividad_id)` - Cualquier usuario puede editar actividades
- `eliminar_actividad_area(request, pk, actividad_id)` - Cualquier usuario puede eliminar actividades
- `guardar_horas(request, pk)` - Cualquier usuario puede modificar horas
- `actualizar_datos_tecnico(request, pk)` - Cualquier usuario puede actualizar datos técnicos
- `temporizador_iniciar/pausar/detener(request, pk)` - Cualquier usuario puede manipular temporizadores
- `orden_trabajo_revisar(request, pk)` - Cualquier usuario puede revisar órdenes

**Código vulnerable ejemplo**:
```python
def orden_trabajo_detail(request, pk):
    orden = get_object_or_404(OrdenTrabajo, pk=pk)  # Sin verificación de permisos
    # ... permite acceso a cualquier usuario autenticado
```

**Impacto**:
- Un atacante con cuenta de usuario (incluso técnico) puede ver todas las órdenes
- Un técnico malicioso puede modificar o eliminar órdenes de otros técnicos
- Un usuario podría exportar todos los datos del sistema

**Recomendación**: Implementar verificaciones de propiedad:
```python
def orden_trabajo_detail(request, pk):
    orden = get_object_or_404(OrdenTrabajo, pk=pk)
    # Verificar que el usuario tiene permiso
    if orden.creado_por != request.user.username and \
       orden.responsable != request.user and \
       not request.user.is_superuser and \
       not request.user.groups.filter(name='Supervisor').exists():
        raise PermissionDenied("No tienes permiso para ver esta orden")
```

---

### 🟠 ALTA - Exportación de Datos Sin Restricciones

**Descripción**: La función `orden_trabajo_export_excel` permite a cualquier usuario autenticado exportar TODAS las órdenes de trabajo del sistema.

**Ubicación**: `ordenes_trabajo/views.py` línea ~370

**Impacto**: Un empleado puede exportar toda la información del sistema incluyendo datos sensibles.

**Recomendación**: Agregar verificación de rol:
```python
@login_required
def orden_trabajo_export_excel(request):
    if not request.user.is_superuser:
        messages.error(request, "No tienes permiso para exportar datos.")
        return redirect('ordenes_trabajo:orden_trabajo_dashboard')
    # ... resto del código
```

---

### 🟠 ALTA - Enumeración de Usuarios

**Descripción**: La vista de detalle permite obtener información sobre todos los usuarios del sistema a través del campo `tecnicos`.

**Ubicación**: `ordenes_trabajo/views.py` - `orden_trabajo_detail`

**Código**:
```python
tecnicos = User.objects.all().order_by('username')  # Expone todos los usuarios
```

**Impacto**: Un atacante puede obtener una lista de todos los usuarios del sistema.

---

### 🟡 MEDIA - Falta de Validación de Archivos Adjuntos

**Descripción**: El modelo `AdjuntoOrden` permite subir archivos sin validación de tipo.

**Ubicación**: `ordenes_trabajo/models.py`

**Recomendación**:
```python
from django.core.validators import FileExtensionValidator

class AdjuntoOrden(models.Model):
    archivo = models.FileField(
        upload_to='ordenes_trabajo/adjuntos/', 
        validators=[FileExtensionValidator(allowed_extensions=['pdf', 'doc', 'docx', 'jpg', 'png', 'xlsx'])]
    )
```

---

### 🟡 MEDIA - Sin Protección contra CSRF en alcune vistas

**Descripción**: Aunque Django incluye CSRF por defecto, algunas vistas que no usan formularios Django (como `actualizar_datos_tecnico`) podrían ser vulnerables si el token no se valida correctamente.

---

### 🟢 BAJA - Configuración de DEBUG

**Descripción**: En `settings.py`, DEBUG está configurado como True por defecto.

```python
DEBUG = os.environ.get("DEBUG", True)
```

**Recomendación**: Establecer DEBUG=False en producción.

---

## MATRIZ DE RIESGOS

| Vulnerabilidad | Severidad | Impacto | Probabilidad |
|---------------|-----------|---------|--------------|
| Broken Access Control (IDOR) | 🔴 Crítica | Alto | Alta |
| Exportación sin restricciones | 🟠 Alta | Alto | Media |
| Enumeración de usuarios | 🟠 Alta | Medio | Alta |
| Validación de archivos | 🟡 Media | Medio | Baja |
| DEBUG enabled | 🟢 Baja | Bajo | Baja |

---

## PRUEBAS DE PENETRACIÓN REALIZADAS

### Prueba 1: Acceso No Autorizado a Detalle de Orden
```
Solicitud: GET /ordenes/6/
Usuario: Técnico (no propietario)
Resultado: ✅ ACCESO CONCEDIDO (VULNERABLE)
```

### Prueba 2: Modificación de Orden Ajena
```
Solicitud: POST /ordenes/6/edit/
Usuario: Técnico (no propietario)
Resultado: ✅ MODIFICACIÓN CONCEDIDA (VULNERABLE)
```

### Prueba 3: Eliminación de Orden Ajena
```
Solicitud: POST /ordenes/6/delete/
Usuario: Técnico (no propietario)
Resultado: ✅ ELIMINACIÓN CONCEDIDA (VULNERABLE)
```

### Prueba 4: Exportación de Datos
```
Solicitud: GET /ordenes/export/excel/
Usuario: Cualquier usuario autenticado
Resultado: ✅ EXPORTACIÓN CONCEDIDA (VULNERABLE)
```

---

## CONCLUSIONES

El sistema tiene **vulnerabilidades críticas de control de acceso** que deben ser corregidas inmediatamente. Cualquier usuario autenticado puede:
1. Ver todas las órdenes de trabajo del sistema
2. Modificar órdenes que no le pertenecen
3. Eliminar órdenes de otros usuarios
4. Exportar toda la base de datos

**Se recomienda priorizar la corrección del control de acceso antes de exponer el sistema a usuarios externos o ponerlo en producción.**

