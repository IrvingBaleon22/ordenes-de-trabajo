@echo off
REM Script para mover la base de datos al disco D: y actualizar configuración

echo ========================================
echo MOVIENDO BASE DE DATOS AL DISCO D:
echo ========================================

REM Crear directorio en D: si no existe
if not exist "D:\django_databases" mkdir "D:\django_databases"

REM Mover base de datos
if exist "db.sqlite3" (
    echo Moviendo db.sqlite3 a D:\django_databases\
    move db.sqlite3 "D:\django_databases\db.sqlite3"
    echo Base de datos movida exitosamente
) else (
    echo db.sqlite3 no encontrado en el directorio actual
)

REM Crear enlace simbólico o actualizar configuración
echo.
echo ========================================
echo ACTUALIZANDO CONFIGURACIÓN DJANGO
echo ========================================

REM Crear archivo de configuración personalizado si no existe
if not exist "core\local_settings.py" (
    echo Creando configuración local...
    echo DATABASES = { > core\local_settings.py
    echo     'default': { >> core\local_settings.py
    echo         'ENGINE': 'django.db.backends.sqlite3', >> core\local_settings.py
    echo         'NAME': 'D:\\\\django_databases\\\\db.sqlite3', >> core\local_settings.py
    echo     } >> core\local_settings.py
    echo } >> core\local_settings.py
    echo. >> core\local_settings.py
    echo # Configuración adicional >> core\local_settings.py
    echo DEBUG = True >> core\local_settings.py
    echo ALLOWED_HOSTS = ['localhost', '127.0.0.1', '192.168.21.189'] >> core\local_settings.py
)

echo.
echo ========================================
echo VERIFICANDO BASE DE DATOS
echo ========================================

if exist "D:\django_databases\db.sqlite3" (
    echo ✅ Base de datos movida correctamente a D:\django_databases\db.sqlite3
    for %%A in ("D:\django_databases\db.sqlite3") do echo Tamaño: %%~zA bytes
) else (
    echo ❌ Error: Base de datos no encontrada en destino
)

echo.
echo ========================================
echo PRÓXIMOS PASOS
echo ========================================
echo.
echo 1. Reinicia el servidor Django
echo 2. Verifica que la aplicación funcione
echo 3. Si hay problemas, ejecuta: python manage.py migrate
echo.
echo ¡Listo! La base de datos ahora está en D:
echo.
pause
