# 🔧 Especificaciones Técnicas - Sistema IUISA

## 📊 Información General del Sistema

- **Nombre del Sistema:** Sistema de Gestión de Órdenes de Trabajo IUISA
- **Versión:** 1.0.0
- **Fecha de Desarrollo:** $(date +%Y-%m-%d)
- **Arquitectura:** Web Application (Django)
- **Metodología:** MVC (Model-View-Controller)

## 🛠️ Tecnologías Utilizadas

### Backend
- **Framework:** Django 4.2.8
- **Lenguaje:** Python 3.11+
- **Base de Datos:** SQLite (desarrollo) / PostgreSQL (producción)
- **Servidor WSGI:** Gunicorn 21.2.0
- **Servidor Web:** Nginx
- **Contenedor:** Docker & Docker Compose

### Frontend
- **Framework CSS:** Bootstrap 5.3
- **JavaScript:** Vanilla JS + jQuery 3.7
- **Iconos:** Font Awesome 6.x
- **Gráficos:** Chart.js (integrado en templates)

### Seguridad
- **Protocolo:** HTTPS/TLS 1.2+
- **Certificados:** SSL/TLS RSA 2048 bits
- **Autenticación:** Django Authentication System
- **Autorización:** Role-Based Access Control (RBAC)
- **Protección:** CSRF, XSS, SQL Injection prevention

### Librerías Python
```
Django==4.2.8
gunicorn==21.2.0
whitenoise==6.6.0
python-dotenv==1.0.1
django-admin-soft-dashboard
openpyxl==3.1.2
xhtml2pdf==0.2.11
cryptography==41.0.7
```

## 🏗️ Arquitectura del Sistema

### Diagrama de Arquitectura

```
┌─────────────────────────────────────────────────────────────┐
│                    Capa de Presentación                     │
│  ┌─────────────────────────────────────────────────────┐    │
│  │                 Nginx (SSL/TLS)                     │    │
│  │  • Puerto 80 → 443 (redirect HTTPS)                │    │
│  │  • Puerto 443 (HTTPS)                              │    │
│  │  • Puerto 5085 (desarrollo HTTP)                   │    │
│  └─────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────┘
                                 │
                                 ▼
┌─────────────────────────────────────────────────────────────┐
│                    Capa de Aplicación                       │
│  ┌─────────────────────────────────────────────────────┐    │
│  │                 Django Application                    │    │
│  │  ┌─────────────────────────────────────────────────┐ │    │
│  │  │              Gunicorn WSGI                     │ │    │
│  │  │  • Puerto 5005 (interno)                       │ │    │
│  │  └─────────────────────────────────────────────────┘ │    │
│  │                                                         │    │
│  │  Apps Django:                                           │    │
│  │  • core (configuración)                                │    │
│  │  • home (autenticación)                                │    │
│  │  • ordenes_trabajo (módulo principal)                 │    │
│  │  • consulta, articulos, llegadas, cronograma         │    │
│  └─────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────┘
                                 │
                                 ▼
┌─────────────────────────────────────────────────────────────┐
│                    Capa de Datos                            │
│  ┌─────────────────────────────────────────────────────┐    │
│  │                 Base de Datos                        │    │
│  │  • SQLite (desarrollo)                              │    │
│  │  • PostgreSQL (producción)                          │    │
│  │  • Archivos: media/ y staticfiles/                 │    │
│  └─────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────┘
```

## 📁 Estructura de Archivos Detallada

### Directorio Raíz
```
django-soft-1759782357-main/
├── 📁 core/                    # Configuración Django
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py            # ⚙️ Configuración principal
│   ├── urls.py                # 🛣️ Rutas principales
│   ├── wsgi.py
│   └── management/
│       └── commands/
│           └── runssl.py      # 🔧 Comando SSL personalizado
├── 📁 home/                    # 🔐 Autenticación
├── 📁 ordenes_trabajo/        # 📋 Módulo principal
├── 📁 consulta/               # 📞 Consultas
├── 📁 articulos/              # 📦 Artículos
├── 📁 llegadas/               # 📥 Llegadas
├── 📁 cronograma/             # 📅 Cronograma
├── 📁 templates/              # 🎨 Plantillas HTML
├── 📁 static/                 # 🎯 Archivos estáticos
├── 📁 media/                  # 📎 Archivos subidos
├── 📁 ssl_certs/              # 🔒 Certificados SSL
│   ├── server.crt            # 📜 Certificado público
│   └── server.key            # 🔑 Clave privada
├── 📁 nginx/                  # 🌐 Configuración web
│   └── appseed-app-ssl.conf  # ⚙️ Nginx con SSL
├── 🐳 docker-compose.yml      # 📦 Configuración Docker
├── 📋 requirements.txt        # 📦 Dependencias Python
├── 🚀 deploy_production.bat   # ⚡ Script de despliegue
└── 📚 *.md                    # 📖 Documentación
```

## 🗄️ Modelo de Datos

### Diagrama Entidad-Relación

```
┌─────────────────┐     ┌─────────────────┐
│     User        │     │ OrdenTrabajo    │
│  ┌─────────────┐│     │  ┌─────────────┐│
│  │ id (PK)     ││     │  │ id (PK)     ││
│  │ username    ││     │  │ folio       ││
│  │ email       ││     │  │ titulo      ││
│  │ groups      ││     │  │ descripcion ││
│  │ is_staff    ││◄────┤  │ creado_por  ││
│  │ is_superuser││     │  │ responsable ││
│  └─────────────┘│     │  │ estado      ││
└─────────────────┘     │  │ prioridad   ││
         │              │  │ fecha_inicio││
         │              │  │ fecha_limite││
         │              │  └─────────────┘│
         │              └─────────────────┘
         │                        │
         │                        │
         ▼                        ▼
┌─────────────────┐     ┌─────────────────┐
│   ActividadArea │     │   Repuesto      │
│  ┌─────────────┐│     │  ┌─────────────┐│
│  │ id (PK)     ││     │  │ id (PK)     ││
│  │ orden_trabajo││     │  │ orden_trabajo││
│  │ tecnico      ││     │  │ descripcion ││
│  │ descripcion  ││     │  │ cantidad    ││
│  │ horas_trabajadas│   │  │ precio      ││
│  │ fecha_registro│   │  └─────────────┘│
│  └─────────────┘│     └─────────────────┘
└─────────────────┘              │
         │                       │
         ▼                       ▼
┌─────────────────┐     ┌─────────────────┐
│ AreaInvolucrada │     │   AdjuntoOrden  │
│  ┌─────────────┐│     │  ┌─────────────┐│
│  │ id (PK)     ││     │  │ id (PK)     ││
│  │ orden_trabajo││     │  │ orden_trabajo││
│  │ area         ││     │  │ archivo     ││
│  └─────────────┘│     │  │ subido_por  ││
└─────────────────┘     │  └─────────────┘│
                        └─────────────────┘
```

### Tablas del Sistema

| Tabla | Descripción | Campos Clave |
|-------|-------------|--------------|
| `OrdenTrabajo` | Órdenes de trabajo principales | folio, estado, responsable |
| `User` | Usuarios del sistema | username, groups, permissions |
| `ActividadArea` | Actividades por técnico | tecnico, horas_trabajadas |
| `Repuesto` | Repuestos utilizados | descripcion, cantidad, precio |
| `AdjuntoOrden` | Archivos adjuntos | archivo, subido_por |
| `AreaInvolucrada` | Áreas participantes | area |
| `HistorialEstado` | Cambios de estado | estado_anterior, estado_nuevo |
| `Consulta` | Consultas registradas | solicitante, estado |
| `Articulo` | Catálogo de artículos | nombre, precio, stock |
| `Llegada` | Registros de recepciones | articulos, cantidad, almacen |

## 🔐 Configuración de Seguridad

### Variables de Entorno
```bash
# Django Core
DEBUG=False
SECRET_KEY=<clave-secreta-50-caracteres>
ALLOWED_HOSTS=192.168.21.189,localhost,127.0.0.1

# Base de Datos
DB_ENGINE=django.db.backends.postgresql
DB_NAME=ordenes_trabajo_prod
DB_USERNAME=iuisa_user
DB_PASSWORD=<password_seguro>
DB_HOST=localhost
DB_PORT=5432

# Email
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=soporte.ti@iuisa.com.mx
EMAIL_HOST_PASSWORD=<app-password>

# Seguridad
SECURE_SSL_REDIRECT=True
SECURE_HSTS_SECONDS=31536000
SECURE_HSTS_INCLUDE_SUBDOMAINS=True
SECURE_HSTS_PRELOAD=True
SECURE_CONTENT_TYPE_NOSNIFF=True
SECURE_BROWSER_XSS_FILTER=True
SESSION_COOKIE_SECURE=True
CSRF_COOKIE_SECURE=True
```

### Headers de Seguridad Implementados
```nginx
# Nginx Configuration
add_header X-Frame-Options DENY;
add_header X-Content-Type-Options nosniff;
add_header X-XSS-Protection "1; mode=block";
add_header Strict-Transport-Security "max-age=31536000; includeSubDomains" always;
add_header Referrer-Policy "strict-origin-when-cross-origin";
```

## 📊 Rendimiento y Escalabilidad

### Requisitos Mínimos
- **CPU:** 1 core
- **RAM:** 2 GB
- **Disco:** 10 GB
- **Red:** 10 Mbps

### Recomendaciones de Producción
- **CPU:** 2+ cores
- **RAM:** 4 GB+
- **Disco:** 50 GB+ SSD
- **Red:** 100 Mbps+

### Configuración Docker
```yaml
# Recursos por contenedor
services:
  appseed-app:
    deploy:
      resources:
        limits:
          cpus: '1.0'
          memory: 1G
        reservations:
          cpus: '0.5'
          memory: 512M

  nginx:
    deploy:
      resources:
        limits:
          cpus: '0.5'
          memory: 256M
```

## 🔄 APIs y Endpoints

### Endpoints Principales

| Método | Endpoint | Descripción | Autenticación |
|--------|----------|-------------|---------------|
| GET | `/` | Dashboard principal | ✅ Requerida |
| GET | `/ordenes/` | Lista de órdenes | ✅ Requerida |
| POST | `/ordenes/create/` | Crear orden | ✅ Requerida |
| GET | `/ordenes/{id}/` | Detalle de orden | ✅ Requerida |
| PUT | `/ordenes/{id}/edit/` | Editar orden | ✅ Requerida |
| DELETE | `/ordenes/{id}/delete/` | Eliminar orden | ✅ Requerida |
| GET | `/admin/` | Panel administración | ✅ Admin requerido |
| POST | `/login/` | Inicio de sesión | ❌ Pública |
| POST | `/logout/` | Cierre de sesión | ✅ Requerida |

### Códigos de Respuesta HTTP
- `200 OK` - Solicitud exitosa
- `201 Created` - Recurso creado
- `302 Found` - Redirección
- `403 Forbidden` - Permisos insuficientes
- `404 Not Found` - Recurso no encontrado
- `500 Internal Server Error` - Error del servidor

## 📈 Monitoreo y Logging

### Logs del Sistema
```python
# settings.py
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'file': {
            'level': 'INFO',
            'class': 'logging.FileHandler',
            'filename': 'logs/django.log',
        },
        'console': {
            'level': 'INFO',
            'class': 'logging.StreamHandler',
        },
    },
    'loggers': {
        'django': {
            'handlers': ['file', 'console'],
            'level': 'INFO',
            'propagate': True,
        },
    },
}
```

### Métricas de Monitoreo
- **Rendimiento:** Tiempo de respuesta, uso de CPU/RAM
- **Disponibilidad:** Uptime de servicios
- **Errores:** Logs de errores y excepciones
- **Uso:** Número de usuarios activos, sesiones

## 🚀 Plan de Despliegue

### Ambiente de Desarrollo
```bash
# Inicio rápido
python manage.py runssl 192.168.21.189:8000 --certificate=ssl_certs/server.crt --key=ssl_certs/server.key
```

### Ambiente de Producción
```bash
# Despliegue completo
docker-compose up -d --build

# Verificación
docker-compose ps
curl -k https://192.168.21.189
```

### Ambiente de Staging
```bash
# Despliegue de pruebas
docker-compose -f docker-compose.staging.yml up -d --build
```

## 🧪 Testing y Calidad

### Tipos de Tests Implementados
- **Unit Tests:** Funciones individuales
- **Integration Tests:** Interacción entre módulos
- **E2E Tests:** Flujos completos de usuario
- **Security Tests:** Validación de vulnerabilidades

### Comando de Tests
```bash
# Ejecutar todos los tests
python manage.py test

# Ejecutar tests específicos
python manage.py test ordenes_trabajo.tests

# Con coverage
coverage run manage.py test
coverage report
```

### Calidad de Código
- **Linting:** flake8, black
- **Type Hints:** mypy
- **Security:** bandit, safety
- **Coverage:** >80% de cobertura

## 📞 Soporte y Mantenimiento

### Versionado
- **Semántico:** MAJOR.MINOR.PATCH
- **Actual:** 1.0.0
- **Próxima:** 1.1.0 (features)
- **Breaking:** 2.0.0 (cambios incompatibles)

### Ciclo de Mantenimiento
- **Releases:** Mensuales
- **Hotfixes:** Según necesidad
- **Security Patches:** Inmediatos
- **EOL:** 2 años de soporte

### Contactos Técnicos
- **Lead Developer:** [Nombre]
- **DevOps:** [Nombre]
- **Security Officer:** [Nombre]
- **Product Owner:** [Nombre]

---

*Especificaciones técnicas detalladas - Sistema de Gestión de Órdenes de Trabajo IUISA*
