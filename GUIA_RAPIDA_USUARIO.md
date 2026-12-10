# 🚀 Guía Rápida de Inicio - Sistema IUISA

## ⚡ Inicio Rápido en 5 Minutos

### Paso 1: Despliegue Automático
```bash
# Ejecutar como administrador
deploy_production.bat
```

### Paso 2: Acceder al Sistema
- **URL:** `https://192.168.21.189`
- **Usuario:** `admin`
- **Contraseña:** `admin123`

### Paso 3: Primeros Pasos
1. Cambiar contraseña de administrador
2. Crear usuarios técnicos y supervisores
3. Configurar áreas de trabajo
4. Crear primera orden de trabajo

---

## 👥 Guía de Usuarios por Rol

### 🔑 Administrador
**Funciones principales:**
- Gestión completa del sistema
- Creación de usuarios
- Exportación de datos
- Configuración del sistema

**Primeros pasos:**
1. Ir a Admin → Users → Add User
2. Crear supervisores y técnicos
3. Configurar grupos y permisos

### 👔 Supervisor
**Funciones principales:**
- Revisar órdenes pendientes
- Aprobar/rechazar solicitudes
- Generar reportes
- Supervisar actividades

**Flujo de trabajo:**
1. Revisar notificaciones en dashboard
2. Ir a "Órdenes" → "Pendientes de Revisión"
3. Aprobar o redirigir órdenes

### 🔧 Técnico
**Funciones principales:**
- Crear órdenes de trabajo
- Registrar actividades
- Controlar tiempos
- Actualizar estados

**Flujo de trabajo:**
1. Crear nueva orden desde dashboard
2. Registrar actividades diarias
3. Actualizar estado cuando termine

---

## 📱 Interfaz de Usuario

### 🏠 Dashboard Principal
- **Métricas generales** (total órdenes, pendientes, etc.)
- **Notificaciones** personalizadas
- **Accesos rápidos** a funciones principales
- **Gráficos de rendimiento**

### 📋 Órdenes de Trabajo
- **Lista completa** con filtros y búsqueda
- **Vista detallada** con historial completo
- **Formularios intuitivos** para creación/edición
- **Control de tiempos** integrado

### 👤 Perfil de Usuario
- **Información personal**
- **Historial de actividades**
- **Estadísticas personales**
- **Configuración de cuenta**

---

## 🔧 Solución de Problemas Comunes

### ❌ "Página no carga"
```bash
# Verificar servicios Docker
docker-compose ps

# Reiniciar servicios
docker-compose restart
```

### ❌ "Error de conexión SSL"
```bash
# Regenerar certificados
python generate_ssl_python.py
docker-compose restart nginx
```

### ❌ "No puedo acceder"
- Verificar credenciales
- Revisar rol y permisos
- Contactar administrador

### ❌ "Archivos no se suben"
- Verificar permisos de carpeta media/
- Revisar tamaño máximo de archivo
- Contactar soporte técnico

---

## 📞 Contactos de Soporte

- **Soporte Técnico:** soporte.ti@iuisa.com.mx
- **Teléfono:** [Número de contacto]
- **Horario:** Lunes a Viernes 8:00 - 18:00

---

## 📋 Checklist de Verificación

### ✅ Después del Despliegue
- [ ] HTTPS funciona correctamente
- [ ] Login funciona con usuario admin
- [ ] Dashboard carga métricas
- [ ] Puedo crear nueva orden
- [ ] Exportación de datos funciona

### ✅ Configuración Inicial
- [ ] Usuario admin configurado
- [ ] Supervisores creados
- [ ] Técnicos registrados
- [ ] Áreas de trabajo definidas
- [ ] Permisos asignados correctamente

---

*Para documentación completa ver `DOCUMENTACION_COMPLETA_SISTEMA.md`*
