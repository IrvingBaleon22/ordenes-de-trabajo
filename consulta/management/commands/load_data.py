from django.core.management.base import BaseCommand
from consulta.models import Consulta
from datetime import datetime

class Command(BaseCommand):
    help = 'Load requisition data from data.txt'

    def handle(self, *args, **options):
        with open('data.txt', 'r', encoding='utf-8') as file:
            for line in file:
                fields = line.strip().split(',')
                if len(fields) != 29:
                    self.stdout.write(self.style.WARNING(f'Skipping line with {len(fields)} fields: {line.strip()}'))
                    continue
                try:
                    fecha_emision = datetime.strptime(fields[10], '%d/%m/%Y') if fields[10] else None
                    fecha_recibo = datetime.strptime(fields[12], '%d/%m/%Y') if fields[12] else None
                    fecha_termino = datetime.strptime(fields[14], '%d/%m/%Y') if fields[14] else None

                    consulta = Consulta(
                        title=fields[0],
                        empresa=fields[1],
                        area_solicitante=fields[2],
                        usuario_solicitante=fields[3],
                        motivo=fields[4],
                        estado=fields[5],
                        flag_estado=fields[6],
                        id_doc=fields[7],
                        tipo_doc=fields[8],
                        folio_doc=fields[9],
                        fecha_emision=fecha_emision,
                        prioridad=fields[11],
                        fecha_recibo=fecha_recibo,
                        recibida_por=fields[13],
                        fecha_termino=fecha_termino,
                        depto_destinado=fields[15],
                        no_cc=fields[16],
                        centro_costo=fields[17],
                        creado_por=fields[18],
                        situacion_req=fields[19],
                        modificado_por=fields[20],
                        autorizador_1=fields[21] or None,
                        cargo_1=fields[22] or None,
                        firma_digital_1=fields[23] or None,
                        nombre_autorizador_1=fields[24] or None,
                        autorizador_2=fields[25] or None,
                        cargo_2=fields[26] or None,
                        firma_digital_2=fields[27] or None,
                        nombre_autorizador_2=fields[28] or None,
                    )
                    consulta.save()
                    self.stdout.write(self.style.SUCCESS(f'Loaded: {consulta.title}'))
                except Exception as e:
                    self.stdout.write(self.style.ERROR(f'Error loading line: {line.strip()} - {str(e)}'))
        self.stdout.write(self.style.SUCCESS('Data loading completed.'))
