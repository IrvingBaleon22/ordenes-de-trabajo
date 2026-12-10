# Plan de Mejoras UX/UI - Dashboards por Rol

## Información Recopilada

### Estado Actual del Sistema:
- **Base Layout**: Diseño profesional con gradiente azul corporativo, tipografía Inter, animaciones suaves
- **Dashboard**: Tarjetas de estadísticas, notificaciones, órdenes recientes
- **Lista de Órdenes**: Filtros, vista móvil adaptativa
- **Detalle de Orden**: Múltiples secciones (estado, trabajo técnico, repuestos, adjuntos, historial)
- **Login**: Diseño profesional con iconos

### Roles del Sistema:
1. **Admin (Superuser)**: Acceso completo, gestión de usuarios, todas las acciones
2. **Supervisor**: Revisión de ODTs, redirigir a áreas, ver todas las órdenes
3. **Técnico**: Registrar trabajo, gestionar órdenes asignadas

---

## Plan de Mejoras

### 1. Mejoras en Dashboard General

#### 1.1 Bienvenida Personalizada por Rol
- Mensaje de bienvenida con nombre de usuario y rol
- Icono distintivo según tipo de usuario
- Fecha y hora actual

#### 1.2 Tarjetas de Estadísticas Mejoradas
- Agregar gráfico de progreso circular para cada estado
- Indicador de tendencia (↑↓) comparando con período anterior
- Tooltip con información adicional al hover

#### 1.3 Sección de Acciones Rápidas
- Botones de acción contextuales según rol
- Accesos directos a tareas frecuentes

### 2. Dashboard Específico por Rol

#### 2.1 Dashboard de Admin Técnico
- **Estadísticas adicionales**:
  - Órdenes por área
  - Órdenes por prioridad
  - Tiempo promedio de resolución
  - Órdenes vencidas
- **Gestión**:
  - Accesos rápidos a gestión de usuarios
  - Exportación de reportes
  - Configuración del sistema

#### 2.2 Dashboard de Supervisor
- **Vista principal**:
  - ODTs pendientes de revisión (prominente)
  - Órdenes por área redirigida
  - Estadísticas por área
- **Acciones rápidas**:
  - Revisar ODT
  - Redirigir a área
  - Ver historial de revisiones

#### 2.3 Dashboard de Técnico
- **Mi trabajo**:
  - Órdenes asignadas a mí
  - Órdenes en proceso
  - Mis horas trabajadas esta semana
- **Acciones rápidas**:
  - Registrar trabajo
  - Actualizar estado
  - Agregar repuesto

### 3. Mejoras en Navegación

#### 3.1 Barra de Navegación Mejorada
- Indicador visual del rol actual
- Menú desplegable de usuario con:
  - Nombre y rol
  - Foto de perfil (si está disponible)
  - Configuración de cuenta
  - Cerrar sesión

#### 3.2 Breadcrumbs (Migas de pan)
- Navegación estructurada en todas las páginas
- Indicador de ubicación actual

### 4. Mejoras en Lista de Órdenes

#### 4.1 Indicador Visual de Estado
- Barra de progreso mostrando estado actual
- Color distintivo para cada estado:
  - Pendiente: Naranja/Amarillo
  - En Proceso: Azul (con animación)
  - Completada: Verde
  - Cancelada: Gris

#### 4.2 Filtros Avanzados
- Filtro por fecha (rango)
- Filtro por área
- Filtro por técnico asignado
- Guardar filtros favoritos

### 5. Mejoras en Detalle de Orden

#### 5.1 Timeline Visual
- Línea de tiempo del ciclo de vida de la orden
- Estados claramente visibles con fechas

#### 5.2 Acciones Contextuales
- Botones de acción según el estado actual
- Cambio de estado rápido sin salir de la página

#### 5.3 Sección de Metadatos
- Información más organizada en tarjetas
- Colapsar secciones menos importantes

### 6. Mejoras Visuales Adicionales

#### 6.1 Sistema de Notificaciones Toast
- Notificaciones emergentes más atractivas
- Iconos según tipo de mensaje
- Animación de entrada/salida

#### 6.2 Loading States
- Indicadores de carga para operaciones largas
- Skeleton loaders para tablas

#### 6.3 Tooltips y Ayudas Contextuales
- Información adicional al hover
- Iconos de ayuda en campos complejos

---

## Archivos a Modificar

1. `ordenes_trabajo/templates/ordenes_trabajo/orden_trabajo_dashboard.html` - Dashboard principal
2. `ordenes_trabajo/templates/ordenes_trabajo/orden_trabajo_list.html` - Lista mejorada
3. `ordenes_trabajo/templates/ordenes_trabajo/orden_trabajo_detail.html` - Detalle mejorado
4. `templates/layouts/base.html` - Navegación mejorada
5. `ordenes_trabajo/views.py` - Datos adicionales para dashboards por rol

---

## Pasos de Implementación

### Paso 1: Actualizar vistas (views.py)
- Agregar contexto de rol en dashboard
- Agregar estadísticas específicas por rol

### Paso 2: Mejorar dashboard general
- Bienvenida personalizada
- Estadísticas con indicadores visuales
- Acciones rápidas según rol

### Paso 3: Mejorar navegación
- Menú de usuario mejorado
- Breadcrumbs

### Paso 4: Mejorar lista de órdenes
- Barra de progreso de estado
- Filtros avanzados

### Paso 5: Mejorar detalle de orden
- Timeline visual
- Acciones contextuales

### Paso 6: Agregar Toast notifications
- Sistema de notificaciones mejorado

---

## Dependencias
- Font Awesome (ya instalado)
- Bootstrap 4.6 (ya instalado)
- Google Fonts Inter (ya instalado)

## Tiempo Estimado de Implementación
- 4-6 horas de desarrollo
- Pruebas: 1 hora

