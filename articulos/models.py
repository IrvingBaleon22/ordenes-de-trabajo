from django.db import models

class Articulo(models.Model):
    empresa = models.CharField(max_length=100, verbose_name='Empresa')
    linea = models.CharField(max_length=100, verbose_name='Línea')
    articulo_microsip = models.CharField(max_length=100, unique=True, verbose_name='Artículo Microsip')
    articulo = models.CharField(max_length=200, verbose_name='Artículo')
    um = models.CharField(max_length=50, verbose_name='U.M')
    grupo = models.CharField(max_length=100, verbose_name='Grupo')

    def __str__(self):
        return f"{self.articulo_microsip} - {self.articulo}"

    class Meta:
        verbose_name = 'Artículo'
        verbose_name_plural = 'Artículos'
