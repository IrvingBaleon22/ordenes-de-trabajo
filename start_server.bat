@echo off
REM Script simple para arreglar y ejecutar el servidor

echo Creando directorio database...
mkdir database 2>nul

echo Moviendo base de datos...
if exist db.sqlite3 move db.sqlite3 database\

echo Iniciando servidor Django...
python manage.py runserver 0.0.0.0:8000

pause
