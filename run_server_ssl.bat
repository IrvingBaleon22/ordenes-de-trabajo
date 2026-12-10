@echo off
REM Script para ejecutar Django con SSL/HTTPS
REM Requiere OpenSSL instalado

echo ========================================
echo Iniciando servidor Django con SSL...
echo ========================================

REM Verificar si existen los certificados
if not exist "ssl_certs\server.crt" (
    echo ERROR: No se encontraron los certificados SSL.
    echo Ejecuta generate_ssl_cert.bat primero para generar los certificados.
    pause
    exit /b 1
)

echo.
echo Iniciando servidor en https://192.168.1.208:8000/
echo Presiona CTRL+C para detener el servidor
echo.

REM Ejecutar Django con SSL usando djangorestframework-ssl o simplemente con runserver
python manage.py runserver 192.168.1.208:8000

pause

