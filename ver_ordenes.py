import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from ordenes_trabajo.models import OrdenTrabajo

print("Total de órdenes:", OrdenTrabajo.objects.count())
print("\nLista de órdenes:")
for o in OrdenTrabajo.objects.all():
    print(f"  ID: {o.id}, Folio: {o.folio}, Empresa: {o.empresa}, Título: {o.titulo}, Estado: {o.estado}")

