#!/usr/bin/env python
"""
Script para actualizar los folios existentes al nuevo formato con 2 dígitos.
Ejecutar con: python actualizar_folios.py
"""

import os
import sys
import django

# Configurar Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from ordenes_trabajo.models import OrdenTrabajo

def actualizar_folios():
    """Actualiza todos los folios existentes al nuevo formato ODT-XXCODIGO"""

    print("Actualizando folios de órdenes de trabajo...")

    # Código de empresa para el folio
    empresa_codigo = {
        'EEP': 'EEP',
        'FRANPOR': 'FLA',
        'BQ PHARMA': 'BQ',
    }

    # Obtener todas las órdenes ordenadas por empresa y fecha de creación
    ordenes = OrdenTrabajo.objects.all().order_by('empresa', 'creado')

    actualizados = 0
    errores = 0

    for empresa in ['EEP', 'FRANPOR', 'BQ PHARMA']:
        # Obtener órdenes de esta empresa ordenadas por ID
        ordenes_empresa = ordenes.filter(empresa=empresa).order_by('id')

        for numero, orden in enumerate(ordenes_empresa, 1):
            try:
                codigo = empresa_codigo.get(empresa, 'ODT')
                nuevo_folio = f"ODT-{numero:02d}{codigo}"

                if orden.folio != nuevo_folio:
                    print(f"Actualizando {orden.folio} -> {nuevo_folio}")
                    orden.folio = nuevo_folio
                    orden.save()
                    actualizados += 1
                else:
                    print(f"Folio {orden.folio} ya está correcto")

            except Exception as e:
                print(f"Error actualizando folio para orden {orden.id}: {e}")
                errores += 1

    print(f"\nProceso completado:")
    print(f"- Folios actualizados: {actualizados}")
    print(f"- Errores: {errores}")

if __name__ == '__main__':
    actualizar_folios()
