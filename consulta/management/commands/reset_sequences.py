from django.core.management.base import BaseCommand
from django.db import connection

class Command(BaseCommand):
    help = 'Reset SQLite sequences for all tables'

    def handle(self, *args, **options):
        cursor = connection.cursor()

        # Get all table names that have sequences
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'")
        tables = cursor.fetchall()

        for table in tables:
            table_name = table[0]
            # Reset sequence to 0 for each table
            cursor.execute(f"UPDATE sqlite_sequence SET seq = 0 WHERE name='{table_name}'")
            self.stdout.write(f'Reset sequence for {table_name} to 0')

        self.stdout.write(self.style.SUCCESS('All sequences reset successfully'))
