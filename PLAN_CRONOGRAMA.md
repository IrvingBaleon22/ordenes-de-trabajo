# Plan: Módulo Cronograma de Actividades

## 1. Información Recopilada

El usuario quiere agregar un módulo de "Cronograma de Actividades" dentro del menú "Mantenimiento" que contenga:

### Datos a mostrar:
- ODT
- EQUIPO
- ÁREA
- TÉCNICO
- DESCRIPCION DEL TRABAJO
- STATUS
- HORAS PROGRAMADAS
- HORAS UTILIZADAS

### Documento de Entrega (PDF) con estructura:
```
ODF                         DESCRIPCION DE LA ODT
-------------------------------------------------
STATUS                     HORAS PROGRAMADAS
FECHA EMISION              HORAS
FECHA PROMETIDA            AREAS   PROG   ACUM   % AVANCE
FECHA ENTREGADO

EMPRESA
EVEREST T

TOTALES

NOMBRE Y FIRMA DE QUIEN ENTREGA        NOMBRE Y FIRMA DE QUIEN RECIBE
```

## 2. Plan de Implementación

### Paso 1: Crear nueva app Django "cronograma"
- Crear estructura de app con models, views, urls, templates

### Paso 2: Modelos necesarios
- El modelo usará los datos existentes de OrdenTrabajo y ActividadArea

### Paso 3: Vistas
- Lista de cronograma (basado en ODT existentes)
- Vista de detalle por ODT
- Generación de PDF de entrega

### Paso 4: URLs
- /cronograma/ - Lista principal
- /cronograma/<id>/ - Detalle
- /cronograma/<id>/pdf - Generar PDF

### Paso 5: Templates
- Template de lista
- Template de documento de entrega

### Paso 6: Menú
- Agregar opción en el menú de navegación

## 3. Archivos a crear/modificar

### Nuevos archivos:
- cronograma/__init__.py
- cronograma/apps.py
- cronograma/admin.py
- cronograma/models.py
- cronograma/views.py
- cronograma/urls.py
- cronograma/forms.py
- cronograma/templates/cronograma/cronograma_list.html
- cronograma/templates/cronograma/cronograma_detail.html

### Archivos a modificar:
- core/settings.py (agregar app)
- core/urls.py (agregar rutas)
- templates/layouts/base.html (agregar al menú)

## 4. Dependencias necesarias
- reportlab (para generar PDFs)

## 5. Pasos siguientes
1. Crear la nueva app
2. Definir modelos
3. Crear vistas
4. Generar PDF
5. Agregar al menú

