# 🚀 Guía de Despliegue - Sistema de Órdenes de Trabajo IUISA

## 📋 Requisitos Previos

- **Docker y Docker Compose** instalados
- **OpenSSL** para generar certificados SSL
- **Python 3.11+** (opcional para desarrollo local)
- **Git** para control de versiones

## 🔐 Configuración SSL

### 1. Generar Certificados SSL

Ejecuta el script de generación de certificados:

```bash
# En Windows
generate_ssl_cert.bat

# O manualmente con OpenSSL
openssl req -x509 -newkey rsa:2048 -keyout ssl_certs/server.key -out ssl_certs/server.crt -days 365 -nodes -subj "/C=MX/ST=Mexico/L=Mexico/O=IUISA/OU=IT/CN=192.168.21.189"
```

Esto crea la carpeta `ssl_certs/` con:
- `server.crt` - Certificado público
- `server.key` - Clave privada

## 🐳 Despliegue con Docker (Recomendado)

### Despliegue Automático

```bash
# Ejecutar como administrador
deploy_production.bat
```

### Despliegue Manual

```bash
# 1. Construir e iniciar servicios
docker-compose up -d --build

# 2. Verificar que los servicios estén ejecutándose
docker-compose ps

# 3. Ver logs si hay problemas
docker-compose logs
```

## 🌐 URLs de Acceso

Después del despliegue, la aplicación estará disponible en:

- **HTTPS (Producción):** `https://192.168.21.189`
- **HTTP (Desarrollo):** `http://192.168.21.189:5085`
- **Admin Django:** `https://192.168.21.189/admin/`

## ⚙️ Configuración de Producción

### Variables de Entorno

1. Copia el archivo de ejemplo:
```bash
cp .env.production .env
```

2. Edita las variables importantes:
```bash
# Edita estos valores
SECRET_KEY=tu-clave-secreta-muy-larga-y-segura
ALLOWED_HOSTS=192.168.21.189,tu-dominio.com
EMAIL_HOST_PASSWORD=tu-password-de-email
```

### Base de Datos

Por defecto usa SQLite. Para producción, configura PostgreSQL:

```bash
# En .env
DB_ENGINE=django.db.backends.postgresql
DB_USERNAME=tu_usuario
DB_PASS=tu_password
DB_HOST=localhost
DB_PORT=5432
DB_NAME=ordenes_trabajo_prod
```

## 🔒 Características de Seguridad

- ✅ **HTTPS obligatorio** con redirect automático
- ✅ **Certificados SSL/TLS** válidos
- ✅ **Headers de seguridad** (HSTS, X-Frame-Options, etc.)
- ✅ **Control de acceso** por roles (Admin, Supervisor, Técnico)
- ✅ **Protección CSRF y XSS**
- ✅ **Cookies seguras** en producción

## 📊 Monitoreo y Mantenimiento

### Verificar Estado de Servicios

```bash
# Ver servicios Docker
docker-compose ps

# Ver logs
docker-compose logs -f appseed-app
docker-compose logs -f nginx

# Ver uso de recursos
docker stats
```

### Backup de Base de Datos

```bash
# Para SQLite
cp db.sqlite3 backup/db_$(date +%Y%m%d_%H%M%S).sqlite3

# Para PostgreSQL
pg_dump ordenes_trabajo_prod > backup/db_$(date +%Y%m%d_%H%M%S).sql
```

### Actualizar Aplicación

```bash
# Detener servicios
docker-compose down

# Actualizar código
git pull origin main

# Reconstruir e iniciar
docker-compose up -d --build
```

## 🚨 Solución de Problemas

### Error de Puerto 443 Ocupado

```bash
# Ver qué proceso usa el puerto
netstat -ano | findstr :443

# Matar proceso si es necesario
taskkill /PID <PID> /F
```

### Error de Certificados SSL

```bash
# Regenerar certificados
rm -rf ssl_certs/
./generate_ssl_cert.bat

# Reiniciar servicios
docker-compose restart
```

### Error de Permisos

```bash
# Asegurar permisos correctos
chmod 600 ssl_certs/server.key
chmod 644 ssl_certs/server.crt
```

## 📞 Soporte

Para soporte técnico:
- Email: soporte.ti@iuisa.com.mx
- Documentación: Ver archivos README.md individuales por app

## ✅ Checklist de Despliegue

- [ ] Certificados SSL generados
- [ ] Variables de entorno configuradas
- [ ] Base de datos migrada
- [ ] Archivos estáticos recolectados
- [ ] Servicios Docker ejecutándose
- [ ] HTTPS accesible en `https://192.168.21.189`
- [ ] Usuario administrador creado
- [ ] Backup configurado

---

**¡La aplicación está lista para producción!** 🎉
