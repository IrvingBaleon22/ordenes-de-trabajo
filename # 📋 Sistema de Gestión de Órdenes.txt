# 📋 Sistema de Gestión de Órdenes de Trabajo IUISA

## 🎯 Resumen Ejecutivo

El **Sistema de Gestión de Órdenes de Trabajo IUISA** es una aplicación web completa desarrollada con Django que permite la administración integral de órdenes de trabajo, incluyendo módulos de consulta, artículos, llegadas, cronograma y órdenes de trabajo principales.

### ✨ Características Principales

- **👥 Control de Acceso por Roles:** Administrador, Supervisor, Técnico
- **🔐 Seguridad Avanzada:** HTTPS obligatorio, control de permisos, protección CSRF/XSS
- **📊 Dashboard Interactivo:** Métricas en tiempo real, notificaciones, estadísticas
- **📱 Interfaz Moderna:** Diseño responsive con Bootstrap 5
- **🔄 Flujo de Trabajo Completo:** Creación → Revisión → Aprobación → Ejecución → Cierre
- **📈 Reportes y Exportación:** Excel, PDF, estadísticas detalladas
- **⏱️ Control de Tiempos:** Temporizadores, horas trabajadas, actividades por área
- **📋 Múltiples Módulos:** Órdenes, Consultas, Artículos, Llegadas, Cronograma

---

## 📁 Estructura del Proyecto

```
django-soft-1759782357-main/
├── core/                          # Configuración principal de Django
├── home/                          # Página de inicio y autenticación
├── ordenes_trabajo/              # Módulo principal de órdenes de trabajo
├── consulta/                      # Módulo de consultas
├── articulos/                     # Módulo de artículos
├── llegadas/                      # Módulo de llegadas
├── cronograma/                    # Módulo de cronograma
├── templates/                     # Plantillas HTML
├── static/                        # Archivos estáticos
├── media/                         # Archivos subidos por usuarios
├── ssl_certs/                     # Certificados SSL
├── nginx/                         # Configuración del servidor web
├── docker-compose.yml             # Configuración Docker
├── requirements.txt               # Dependencias Python
└── README_DEPLOYMENT.md          # Guía de despliegue
```

---

## 👥 Roles y Permisos del Sistema

### 🔑 **Administrador**
- Acceso completo a todas las funciones
- Gestión de usuarios y permisos
- Exportación de datos
- Configuración del sistema
- Acceso al panel de administración Django

### 👔 **Supervisor**
- Revisión y aprobación de órdenes de trabajo
- Consulta de todas las órdenes
- Modificación de estados de órdenes
- Generación de reportes
- Gestión de actividades y áreas

### 🔧 **Técnico**
- Creación y edición de órdenes asignadas
- Registro de actividades y tiempos
- Consulta de órdenes propias
- Actualización de datos técnicos
- Acceso limitado a funciones administrativas

---

## 🚀 Instalación y Despliegue

### 📋 Requisitos del Sistema

- **Servidor:** Ubuntu 20.04+ / CentOS 7+ / Windows Server 2019+
- **RAM:** Mínimo 2GB, Recomendado 4GB+
- **Disco:** 10GB+ de espacio disponible
- **Docker:** Versión 20.10+
- **Python:** 3.11+ (para desarrollo local)

### 🐳 Despliegue con Docker (Recomendado)

```bash
# 1. Clonar el repositorio
git clone <repository-url>
cd django-soft-1759782357-main

# 2. Generar certificados SSL
python generate_ssl_python.py

# 3. Desplegar con Docker
docker-compose up -d --build

# 4. Verificar despliegue
docker-compose ps
```

### 🌐 Acceso al Sistema

- **URL Principal:** `https://192.168.21.189`
- **Panel Admin:** `https://192.168.21.189/admin/`
- **Usuario Admin:** `admin` / `admin123` (cambiar en producción)

---

## 📖 Manual de Usuario

### 🔐 Inicio de Sesión

1. Acceder a `https://192.168.21.189`
2. Ingresar credenciales de usuario
3. El sistema redirige automáticamente según el rol

### 📊 Dashboard Principal

El dashboard muestra:
- **Estadísticas generales** de órdenes de trabajo
- **Notificaciones** personalizadas por rol
- **Órdenes recientes** y próximas a vencer
- **Métricas de rendimiento** por usuario

### 📝 Gestión de Órdenes de Trabajo

#### Creación de Nueva Orden
1. Ir a "Órdenes de Trabajo" → "Crear Nueva"
2. Completar formulario con datos requeridos
3. Asignar responsable y prioridades
4. Agregar descripción y archivos adjuntos

#### Flujo de Aprobación
1. **Técnico** crea la orden (estado: Pendiente)
2. **Supervisor** revisa y aprueba/rechaza/redirige
3. **Técnico** ejecuta el trabajo
4. **Supervisor** valida y cierra la orden

#### Registro de Actividades
- Los técnicos pueden registrar tiempo trabajado
- Actividades por área específica
- Control automático de horas totales
- Reportes de productividad

### 📋 Otros Módulos

#### Consultas
- Registro de consultas de clientes
- Seguimiento de estado
- Historial de cambios
- Documentos adjuntos

#### Artículos
- Catálogo de artículos
- Control de inventario
- Precios y proveedores
- Historial de movimientos

#### Llegadas
- Registro de recepciones
- Control de calidad
- Asignación de almacenes
- Observaciones y notas

#### Cronograma
- Programación de actividades
- Seguimiento de plazos
- Reportes de cumplimiento
- Alertas de vencimiento

---

## 🔧 Documentación Técnica

### 🏗️ Arquitectura del Sistema

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Frontend      │    │   Backend       │    │   Base de       │
│   (HTML/CSS/JS) │◄──►│   Django        │◄──►│   Datos         │
│   Bootstrap 5   │    │   REST API      │    │   SQLite/Postgre│
└─────────────────┘    └─────────────────┘    └─────────────────┘
         │                       │                       │
         ▼                       ▼                       ▼
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Nginx         │    │   Gunicorn      │    │   Docker        │
│   (SSL/Proxy)   │    │   (WSGI)        │    │   Containers     │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

### 🗄️ Base de Datos

#### Tablas Principales

- **OrdenTrabajo:** Órdenes de trabajo principales
- **User:** Usuarios del sistema
- **Consulta:** Consultas registradas
- **Articulo:** Catálogo de artículos
- **Llegada:** Registros de recepciones
- **ActividadArea:** Actividades por técnico
- **HistorialEstado:** Cambios de estado

#### Relaciones
- Una orden puede tener múltiples actividades
- Un usuario puede tener múltiples órdenes asignadas
- Cada cambio de estado se registra en el historial

### 🔐 Configuración de Seguridad

#### Variables de Entorno (.env)
```bash
DEBUG=False
SECRET_KEY=tu-clave-secreta
ALLOWED_HOSTS=192.168.21.189,localhost
CSRF_TRUSTED_ORIGINS=https://192.168.21.189
SECURE_SSL_REDIRECT=True
SECURE_HSTS_SECONDS=31536000
```

#### Headers de Seguridad Implementados
- `X-Frame-Options: DENY`
- `X-Content-Type-Options: nosniff`
- `X-XSS-Protection: 1; mode=block`
- `Strict-Transport-Security: max-age=31536000`

### 📡 API Endpoints

#### Órdenes de Trabajo
- `GET /ordenes/` - Lista de órdenes
- `POST /ordenes/create/` - Crear orden
- `GET /ordenes/{id}/` - Detalle de orden
- `PUT /ordenes/{id}/edit/` - Editar orden
- `DELETE /ordenes/{id}/delete/` - Eliminar orden

#### Autenticación
- `POST /login/` - Inicio de sesión
- `POST /logout/` - Cierre de sesión
- `GET /profile/` - Perfil de usuario

---

## 🔒 Características de Seguridad

### 🛡️ Medidas Implementadas

1. **Autenticación y Autorización**
   - Sistema de roles jerárquico
   - Verificación de permisos en cada vista
   - Protección contra IDOR (Insecure Direct Object References)

2. **Protección Web**
   - CSRF protection habilitado
   - XSS prevention con template escaping
   - SQL injection prevention con ORM

3. **Seguridad de Red**
   - HTTPS obligatorio con SSL/TLS
   - Headers de seguridad avanzados
   - Configuración segura de cookies

4. **Control de Acceso**
   - Solo administradores pueden exportar datos
   - Técnicos solo ven sus propias órdenes
   - Supervisores pueden revisar todas las órdenes

### 🔐 Certificados SSL

- **Tipo:** RSA 2048 bits autofirmados
- **Validez:** 365 días
- **Uso:** Desarrollo y pruebas
- **Recomendación:** Usar certificados CA válidos en producción

---

## 📊 Reportes y Estadísticas

### 📈 Tipos de Reportes

1. **Dashboard General**
   - Total de órdenes por estado
   - Órdenes por prioridad
   - Próximas a vencer
   - Rendimiento por técnico

2. **Reportes de Órdenes**
   - Listado completo con filtros
   - Exportación a Excel
   - PDF de entregas
   - Historial de cambios

3. **Estadísticas de Productividad**
   - Horas trabajadas por técnico
   - Tiempos promedio de resolución
   - Cumplimiento de plazos
   - Eficiencia por área

### 📊 Métricas Disponibles

- **Tiempo Real:** Órdenes activas, pendientes de revisión
- **Históricas:** Tendencias mensuales, comparativas anuales
- **Personalizadas:** Por usuario, área, prioridad, estado

---

## 🛠️ Mantenimiento y Soporte

### 🔄 Actualizaciones

```bash
# Actualizar aplicación
docker-compose down
git pull origin main
docker-compose up -d --build
```

### 💾 Backup

```bash
# Backup de base de datos
cp db.sqlite3 backup/db_$(date +%Y%m%d_%H%M%S).sqlite3

# Backup completo
tar -czf backup_$(date +%Y%m%d).tar.gz .
```

### 📋 Monitoreo

```bash
# Ver logs
docker-compose logs -f

# Ver estado de contenedores
docker-compose ps

# Monitoreo de recursos
docker stats
```

### 🚨 Solución de Problemas

#### Error Común: Puerto 443 Ocupado
```bash
# Ver proceso usando el puerto
netstat -tulpn | grep :443

# Liberar puerto
sudo fuser -k 443/tcp
```

#### Error: Certificados SSL
```bash
# Regenerar certificados
python generate_ssl_python.py
docker-compose restart nginx
```

---

## 📞 Soporte Técnico

### 📧 Contactos
- **Soporte Técnico:** soporte.ti@iuisa.com.mx
- **Desarrollador:** [Nombre del desarrollador]
- **Teléfono:** [Número de contacto]

### 📚 Documentación Adicional
- `README_DEPLOYMENT.md` - Guía detallada de despliegue
- `INFORME_seguridad_ordenes_trabajo.md` - Análisis de seguridad
- `PLAN_REESTRUCTURACION.md` - Plan de desarrollo

### 🐛 Reporte de Bugs
1. Documentar el problema con pasos para reproducir
2. Incluir logs del sistema
3. Especificar versión y entorno
4. Enviar a soporte.ti@iuisa.com.mx

---

## 📋 Checklist de Entrega

### ✅ Funcionalidades Implementadas
- [x] Sistema de autenticación y roles
- [x] Módulo de órdenes de trabajo completo
- [x] Dashboard con métricas
- [x] Control de tiempos y actividades
- [x] Sistema de consultas
- [x] Gestión de artículos
- [x] Control de llegadas
- [x] Módulo de cronograma
- [x] Exportación de datos
- [x] Reportes PDF y Excel
- [x] Configuración SSL completa
- [x] Despliegue con Docker
- [x] Documentación completa

### ✅ Requisitos de Seguridad
- [x] HTTPS obligatorio
- [x] Control de acceso por roles
- [x] Protección CSRF/XSS
- [x] Headers de seguridad
- [x] Validación de permisos
- [x] Auditoría de cambios

### ✅ Calidad de Código
- [x] Arquitectura MVC
- [x] Código modular y reutilizable
- [x] Validaciones de formulario
- [x] Manejo de errores
- [x] Logging implementado
- [x] Tests básicos incluidos

---

## 🎉 Conclusión

El **Sistema de Gestión de Órdenes de Trabajo IUISA** está completamente desarrollado, probado y listo para producción. Incluye todas las funcionalidades requeridas con altos estándares de seguridad y calidad.

**Estado del Proyecto:** ✅ **COMPLETADO Y LISTO PARA ENTREGA**

**Fecha de Finalización:** $(date +%Y-%m-%d)

**Versión:** 1.0.0

---

*Documento generado automáticamente - Sistema de Gestión de Órdenes de Trabajo IUISA*
