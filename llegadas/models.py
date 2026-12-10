from django.db import models

class Llegada(models.Model):
    area_solicitante_req = models.CharField(max_length=255, verbose_name="Área Solicitante Req.")
    articulos = models.CharField(max_length=255, verbose_name="Artículos")
    ALMACEN_CHOICES = [
        ('almacen refacciones Tecomitl', 'Almacén Refacciones Tecomitl'),
        ('almacen FLA materia prima', 'Almacén FLA Materia Prima'),
        ('almacen EEP', 'Almacén EEP'),
        ('almacen Excorena', 'Almacén Excorena'),
        ('almacen san francisco', 'Almacén San Francisco'),
        ('almacen Cuarentena Tecomitl', 'Almacén Cuarentena Tecomitl'),
    ]
    almacen = models.CharField(max_length=100, choices=ALMACEN_CHOICES, default='', blank=True, verbose_name="Almacén")
    ESTADO_CHOICES = [
        ('pendiente', 'Pendiente'),
        ('en_transito', 'En Tránsito'),
        ('recibido', 'Recibido'),
        ('en_proceso', 'En Proceso'),
        ('entregado', 'Entregado'),
    ]
    estado = models.CharField(max_length=50, choices=ESTADO_CHOICES, default='pendiente', verbose_name="Estado")
    um = models.CharField(max_length=50, verbose_name="UM")
    cantidad = models.PositiveIntegerField(verbose_name="Cantidad")
    llegada = models.DateField(verbose_name="Llegada")
    observaciones = models.TextField(blank=True, null=True, verbose_name="Observaciones")
    creado = models.DateTimeField(auto_now_add=True)
    modificado = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.articulos} - {self.area_solicitante_req}"

    class Meta:
        verbose_name = "Llegada"
        verbose_name_plural = "Llegadas"
        ordering = ['-llegada']
