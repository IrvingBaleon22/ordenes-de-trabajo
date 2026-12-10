from django.db import models
from django.contrib.auth.models import User

class Consulta(models.Model):
    title = models.CharField(max_length=255)
    empresa = models.CharField(max_length=255)
    area_solicitante = models.CharField(max_length=255)
    usuario_solicitante = models.CharField(max_length=255)
    motivo = models.TextField()
    estado = models.CharField(max_length=100)
    flag_estado = models.CharField(max_length=50)
    id_doc = models.CharField(max_length=100, unique=True)
    tipo_doc = models.CharField(max_length=100)
    folio_doc = models.CharField(max_length=100)
    fecha_emision = models.DateTimeField()
    prioridad = models.CharField(max_length=50)
    fecha_recibo = models.DateTimeField()
    recibida_por = models.CharField(max_length=255)
    fecha_termino = models.DateTimeField(null=True, blank=True)
    depto_destinado = models.CharField(max_length=255)
    no_cc = models.CharField(max_length=100)
    centro_costo = models.CharField(max_length=100)
    creado = models.DateTimeField(auto_now_add=True)
    creado_por = models.CharField(max_length=255)
    situacion_req = models.TextField()
    modificado = models.DateTimeField(auto_now=True)
    modificado_por = models.CharField(max_length=255)
    autorizador_1 = models.CharField(max_length=255, blank=True, null=True)
    cargo_1 = models.CharField(max_length=255, blank=True, null=True)
    firma_digital_1 = models.CharField(max_length=255, blank=True, null=True)
    nombre_autorizador_1 = models.CharField(max_length=255, blank=True, null=True)
    autorizador_2 = models.CharField(max_length=255, blank=True, null=True)
    cargo_2 = models.CharField(max_length=255, blank=True, null=True)
    firma_digital_2 = models.CharField(max_length=255, blank=True, null=True)
    nombre_autorizador_2 = models.CharField(max_length=255, blank=True, null=True)
    excel_file = models.FileField(upload_to='excels/', blank=True, null=True)

    def __str__(self):
        return self.title

class Comment(models.Model):
    consulta = models.ForeignKey(Consulta, on_delete=models.CASCADE, related_name='comments')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Comment by {self.user.username} on {self.consulta.title}"

class PurchaseItem(models.Model):
    consulta = models.ForeignKey(Consulta, on_delete=models.CASCADE, related_name='purchase_items')
    description = models.CharField(max_length=255)
    quantity = models.PositiveIntegerField()
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)
    total_price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        self.total_price = self.quantity * self.unit_price
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.description} - {self.consulta.title}"

import os

class DocumentAttachment(models.Model):
    consulta = models.ForeignKey(Consulta, on_delete=models.CASCADE, related_name='attachments')
    file = models.FileField(upload_to='documents/')
    uploaded_by = models.ForeignKey(User, on_delete=models.CASCADE)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.file.name} - {self.consulta.title}"

    @property
    def file_exists(self):
        return self.file and os.path.exists(self.file.path)

class StatusChangeHistory(models.Model):
    consulta = models.ForeignKey(Consulta, on_delete=models.CASCADE, related_name='status_history')
    old_status = models.CharField(max_length=100)
    new_status = models.CharField(max_length=100)
    changed_by = models.ForeignKey(User, on_delete=models.CASCADE)
    changed_at = models.DateTimeField(auto_now_add=True)
    notes = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"Status change for {self.consulta.title}: {self.old_status} -> {self.new_status}"

    class Meta:
        ordering = ['-changed_at']
