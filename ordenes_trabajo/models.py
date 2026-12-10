from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator


class OrdenTrabajo(models.Model):
    PRIORIDAD_CHOICES = [
        ('alta', 'Alta'),
        ('media', 'Media'),
        ('baja', 'Baja'),
    ]
    
    ESTADO_CHOICES = [
        ('pendiente', 'Pendiente'),
        ('en_proceso', 'En Proceso'),
        ('completada', 'Completada'),
        ('cancelada', 'Cancelada'),
    ]
    
    TIPO_TRABAJO_CHOICES = [
        ('preventivo', 'Preventivo'),
        ('correctivo', 'Correctivo'),
        ('predictivo', 'Predictivo'),
        ('mejora', 'Mejora'),
        ('instalacion', 'Instalación'),
        ('revision', 'Revisión'),
        ('otro', 'Otro'),
    ]

    # Folio auto-incremental
    folio = models.CharField(max_length=20, unique=True, verbose_name='Folio ODT', blank=True, null=True)
    
    # Empresa
    EMPRESA_CHOICES = [
        ('EEP', 'EEP'),
    ]
    empresa = models.CharField(max_length=100, choices=EMPRESA_CHOICES, blank=True, null=True, verbose_name='Empresa')
    
    titulo = models.CharField(max_length=255, verbose_name='Título')
    descripcion = models.TextField(verbose_name='Descripción')
    
    # Área Solicitante con lista desplegable
    AREA_CHOICES = [
        ('Mantenimiento', 'Mantenimiento'),
        ('Producción', 'Producción'),
        ('Calidad', 'Calidad'),
        ('Almacén', 'Almacén'),
        ('Administración', 'Administración'),
        ('Recursos Humanos', 'Recursos Humanos'),
        ('TI', 'TI'),
        ('Compras', 'Compras'),
        ('Ingeniería', 'Ingeniería'),
        ('Seguridad', 'Seguridad'),
    ]
    area_solicitante = models.CharField(max_length=100, choices=AREA_CHOICES, blank=True, null=True, verbose_name='Área Solicitante')
    
    prioridad = models.CharField(max_length=20, choices=PRIORIDAD_CHOICES, default='media', verbose_name='Prioridad')
    estado = models.CharField(max_length=20, choices=ESTADO_CHOICES, default='pendiente', verbose_name='Estado')
    fecha_inicio = models.DateTimeField(verbose_name='Fecha de Inicio')
    fecha_limite = models.DateTimeField(verbose_name='Fecha Límite')
    
    # Responsable/Técnico asignado
    responsable = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='ordenes_asignadas', verbose_name='Técnico Asignado')
    
    # Supervisor que aprueba la orden
    supervisor = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='ordenes_supervisadas', verbose_name='Supervisor')
    
    # Área ejecutante (quien realiza el trabajo)
    area_ejecutante = models.CharField(max_length=255, blank=True, null=True, verbose_name='Área Ejecutante')
    
    # Equipo y Trabajo
    equipo = models.CharField(max_length=255, blank=True, null=True, verbose_name='Equipo')
    descripcion_trabajo = models.TextField(blank=True, null=True, verbose_name='Descripción del Trabajo Realizado')
    horas_programadas = models.DecimalField(max_digits=5, decimal_places=2, default=0, verbose_name='Horas Programadas')
    horas_utilizadas = models.DecimalField(max_digits=5, decimal_places=2, default=0, verbose_name='Horas Utilizadas')
    
    # Temporizador
    TEMPORIZADOR_DETENIDO = 'detenido'
    TEMPORIZADOR_EN_MARCHA = 'en_marcha'
    TEMPORIZADOR_PAUSADO = 'pausado'
    TEMPORIZADOR_ESTADO_CHOICES = [
        (TEMPORIZADOR_DETENIDO, 'Detenido'),
        (TEMPORIZADOR_EN_MARCHA, 'En Marcha'),
        (TEMPORIZADOR_PAUSADO, 'Pausado'),
    ]
    temporizador_estado = models.CharField(max_length=20, choices=TEMPORIZADOR_ESTADO_CHOICES, default=TEMPORIZADOR_DETENIDO, verbose_name='Estado del Temporizador')
    temporizador_inicio = models.DateTimeField(null=True, blank=True, verbose_name='Inicio del Temporizador')
    temporizador_acumulado = models.IntegerField(default=0, verbose_name='Tiempo Acumulado (segundos)')
    
    tipo_trabajo = models.CharField(max_length=50, choices=TIPO_TRABAJO_CHOICES, default='preventivo', verbose_name='Tipo de Trabajo')
    notas = models.TextField(blank=True, null=True, verbose_name='Notas/Observaciones')
    
    # Firmas
    firma_tecnico = models.CharField(max_length=255, blank=True, null=True, verbose_name='Firma del Técnico')
    fecha_firma_tecnico = models.DateTimeField(null=True, blank=True, verbose_name='Fecha Firma Técnico')
    
    firma_supervisor = models.CharField(max_length=255, blank=True, null=True, verbose_name='Firma del Supervisor')
    fecha_firma_supervisor = models.DateTimeField(null=True, blank=True, verbose_name='Fecha Firma Supervisor')
    
    firma_usuario_conformidad = models.CharField(max_length=255, blank=True, null=True, verbose_name='Firma de Conformidad Usuario')
    fecha_firma_usuario = models.DateTimeField(null=True, blank=True, verbose_name='Fecha Firma Usuario')
    nombre_usuario_conformidad = models.CharField(max_length=255, blank=True, null=True, verbose_name='Nombre del Usuario que Autoriza')
    
    # Área ejecutante firma
    firma_area_ejecutante = models.CharField(max_length=255, blank=True, null=True, verbose_name='Firma Área Ejecutante')
    fecha_firma_area_ejecutante = models.DateTimeField(null=True, blank=True, verbose_name='Fecha Firma Área Ejecutante')
    nombre_area_ejecutante = models.CharField(max_length=255, blank=True, null=True, verbose_name='Nombre Área Ejecutante')
    
    # Estado de firmas
    FIRMA_PENDIENTE = 'pendiente'
    FIRMA_COMPLETADA = 'completada'
    ESTADO_FIRMA_CHOICES = [
        (FIRMA_PENDIENTE, 'Pendiente'),
        (FIRMA_COMPLETADA, 'Completada'),
    ]
    estado_firma_tecnico = models.CharField(max_length=20, choices=ESTADO_FIRMA_CHOICES, default=FIRMA_PENDIENTE, verbose_name='Estado Firma Técnico')
    estado_firma_supervisor = models.CharField(max_length=20, choices=ESTADO_FIRMA_CHOICES, default=FIRMA_PENDIENTE, verbose_name='Estado Firma Supervisor')
    estado_firma_usuario = models.CharField(max_length=20, choices=ESTADO_FIRMA_CHOICES, default=FIRMA_PENDIENTE, verbose_name='Estado Firma Usuario')
    estado_firma_area_ejecutante = models.CharField(max_length=20, choices=ESTADO_FIRMA_CHOICES, default=FIRMA_PENDIENTE, verbose_name='Estado Firma Área Ejecutante')
    
    # Redirección de ODT
    REVISION_CHOICES = [
        ('sin_revisar', 'Sin Revisar'),
        ('aprobada', 'Aprobada'),
        ('redirigida', 'Redirigida'),
        ('cancelada', 'Cancelada'),
    ]
    estado_revision = models.CharField(max_length=20, choices=REVISION_CHOICES, default='sin_revisar', verbose_name='Estado de Revisión')
    area_redirigida = models.CharField(max_length=255, blank=True, null=True, verbose_name='Área Redirigida')
    motivo_redireccion = models.TextField(blank=True, null=True, verbose_name='Motivo de Redirección')
    revisado_por = models.CharField(max_length=255, blank=True, null=True, verbose_name='Revisado Por')
    fecha_revision = models.DateTimeField(null=True, blank=True, verbose_name='Fecha de Revisión')
    
    creado_por = models.CharField(max_length=255, verbose_name='Creado Por')
    modificado_por = models.CharField(max_length=255, blank=True, null=True, verbose_name='Modificado Por')
    creado = models.DateTimeField(auto_now_add=True, verbose_name='Fecha de Creación')
    modificado = models.DateTimeField(auto_now=True, verbose_name='Última Modificación')

    def save(self, *args, **kwargs):
        if not self.folio:
            # Código de empresa para el folio
            empresa_codigo = {
                'EEP': 'EEP',
                'FRANPOR': 'FLA',
                'BQ PHARMA': 'BQ',
            }
            codigo = empresa_codigo.get(self.empresa, 'ODT')
            
            # Contador por empresa
            ultimo_folio = OrdenTrabajo.objects.filter(empresa=self.empresa).order_by('-id').first()
            if ultimo_folio and ultimo_folio.folio:
                try:
                    # Extraer el número del folio anterior (ej: ODT-01EEP -> 1)
                    ultimo_num = int(ultimo_folio.folio.split('-')[1].replace(codigo, ''))
                    nuevo_num = ultimo_num + 1
                except:
                    nuevo_num = 1
            else:
                nuevo_num = 1
            
            # Formato con 2 dígitos padded (ODT-01EEP, ODT-01FLA, ODT-01BQ)
            self.folio = f"ODT-{nuevo_num:02d}{codigo}"
        
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.folio} - {self.titulo}"

    class Meta:
        verbose_name = 'Orden de Trabajo'
        verbose_name_plural = 'Órdenes de Trabajo'
        ordering = ['-creado']


class Repuesto(models.Model):
    orden_trabajo = models.ForeignKey(OrdenTrabajo, on_delete=models.CASCADE, related_name='repuestos')
    descripcion = models.CharField(max_length=255, verbose_name='Descripción del Repuesto')
    cantidad = models.PositiveIntegerField(verbose_name='Cantidad')
    costo_unitario = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name='Costo Unitario')
    costo_total = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True, verbose_name='Costo Total')
    creado = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        self.costo_total = self.cantidad * self.costo_unitario
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.descripcion} - {self.cantidad} unidades"

    class Meta:
        verbose_name = 'Repuesto'
        verbose_name_plural = 'Repuestos'


class AdjuntoOrden(models.Model):
    orden_trabajo = models.ForeignKey(OrdenTrabajo, on_delete=models.CASCADE, related_name='adjuntos')
    archivo = models.FileField(upload_to='ordenes_trabajo/adjuntos/', verbose_name='Archivo')
    descripcion = models.CharField(max_length=255, blank=True, null=True, verbose_name='Descripción')
    subido_por = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='Subido Por')
    subido_en = models.DateTimeField(auto_now_add=True, verbose_name='Fecha de Subida')

    def __str__(self):
        return f"{self.archivo.name} - {self.orden_trabajo.titulo}"

    class Meta:
        verbose_name = 'Adjunto'
        verbose_name_plural = 'Adjuntos'
        ordering = ['-subido_en']


class HistorialEstado(models.Model):
    orden_trabajo = models.ForeignKey(OrdenTrabajo, on_delete=models.CASCADE, related_name='historial_estados')
    estado_anterior = models.CharField(max_length=50, verbose_name='Estado Anterior')
    estado_nuevo = models.CharField(max_length=50, verbose_name='Estado Nuevo')
    cambiado_por = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='Cambiado Por')
    cambiado_en = models.DateTimeField(auto_now_add=True, verbose_name='Fecha de Cambio')
    notas = models.TextField(blank=True, null=True, verbose_name='Notas')

    def __str__(self):
        return f"{self.orden_trabajo.folio}: {self.estado_anterior} -> {self.estado_nuevo}"

    class Meta:
        verbose_name = 'Historial de Estado'
        verbose_name_plural = 'Historial de Estados'
        ordering = ['-cambiado_en']


class ActividadOrden(models.Model):
    """Modelo para registrar actividades realizadas en una orden de trabajo"""
    orden_trabajo = models.ForeignKey(OrdenTrabajo, on_delete=models.CASCADE, related_name='actividades')
    descripcion = models.TextField(verbose_name='Descripción de la Actividad')
    realizado_por = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='Realizado Por')
    fecha_registro = models.DateTimeField(auto_now_add=True, verbose_name='Fecha de Registro')
    
    def __str__(self):
        return f"Actividad en {self.orden_trabajo.folio} - {self.fecha_registro}"
    
    class Meta:
        verbose_name = 'Actividad'
        verbose_name_plural = 'Actividades'
        ordering = ['-fecha_registro']


class AreaInvolucrada(models.Model):
    """Modelo para registrar múltiples áreas involucradas en una orden de trabajo"""
    orden_trabajo = models.ForeignKey(OrdenTrabajo, on_delete=models.CASCADE, related_name='areas_involucradas')
    area = models.CharField(max_length=100, verbose_name='Área')
    
    AREA_EJECUTANTE_CHOICES = [
        ('Taller Mecánico', 'Taller Mecánico'),
        ('Mantenimiento', 'Mantenimiento'),
        ('Electricidad', 'Electricidad'),
        ('Instrumentación', 'Instrumentación'),
        ('Plomería', 'Plomería'),
        ('Pintura', 'Pintura'),
        ('Soldadura', 'Soldadura'),
        ('Carpintería', 'Carpintería'),
        ('Limpieza', 'Limpieza'),
        ('Seguridad', 'Seguridad'),
        ('Producción', 'Producción'),
        ('Calidad', 'Calidad'),
        ('Otro', 'Otro'),
    ]
    
    def __str__(self):
        return f"{self.orden_trabajo.folio} - {self.area}"
    
    class Meta:
        verbose_name = 'Área Involucrada'
        verbose_name_plural = 'Áreas Involucradas'
        ordering = ['area']


class ActividadArea(models.Model):
    """Modelo para que cada técnico registre lo que realizó en un área específica"""
    orden_trabajo = models.ForeignKey(OrdenTrabajo, on_delete=models.CASCADE, related_name='actividades_areas')
    area_ejecutante = models.CharField(max_length=100, verbose_name='Área Ejecutante')
    tecnico = models.ForeignKey(User, on_delete=models.CASCADE, related_name='actividades_areas', verbose_name='Técnico')
    descripcion_trabajo = models.TextField(verbose_name='Trabajo Realizado')
    horas_trabajadas = models.DecimalField(max_digits=5, decimal_places=2, default=0, verbose_name='Horas Trabajadas')
    fecha_registro = models.DateTimeField(auto_now_add=True, verbose_name='Fecha de Registro')
    fecha_actualizacion = models.DateTimeField(auto_now=True, verbose_name='Última Actualización')
    
    def __str__(self):
        return f"{self.orden_trabajo.folio} - {self.area_ejecutante} - {self.tecnico.username}"
    
    class Meta:
        verbose_name = 'Actividad por Área'
        verbose_name_plural = 'Actividades por Área'
        ordering = ['-fecha_registro']


class HorasPorArea(models.Model):
    """Modelo para almacenar las horas programadas por área para cada orden de trabajo"""
    orden_trabajo = models.ForeignKey(OrdenTrabajo, on_delete=models.CASCADE, related_name='horas_por_area')
    area = models.CharField(max_length=100, verbose_name='Área')
    horas_programadas = models.DecimalField(max_digits=5, decimal_places=2, default=0, verbose_name='Horas Programadas')
    creado = models.DateTimeField(auto_now_add=True, verbose_name='Fecha de Creación')
    modificado = models.DateTimeField(auto_now=True, verbose_name='Última Modificación')

    def __str__(self):
        return f"{self.orden_trabajo.folio} - {self.area}: {self.horas_programadas} hrs"

    class Meta:
        verbose_name = 'Horas por Área'
        verbose_name_plural = 'Horas por Área'
        unique_together = ['orden_trabajo', 'area']
        ordering = ['area']

