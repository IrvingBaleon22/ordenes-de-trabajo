@echo off
REM Script para generar certificado SSL autofirmado para desarrollo
REM Ejecutar este script como administrador

echo ========================================
echo Generando certificado SSL...
echo ========================================

REM Crear directorio para certificados si no existe
if not exist "ssl_certs" mkdir ssl_certs

REM Generar clave privada y certificado
openssl req -x509 -newkey rsa:2048 -keyout ssl_certs\server.key -out ssl_certs\server.crt -days 365 -nodes -subj "/C=MX/ST=Mexico/L=Mexico/O=IUISA/OU=IT/CN=192.168.21.189"

echo.
echo ========================================
echo Certificado generado exitosamente!
echo ========================================
echo.
echo Archivos creados en carpeta ssl_certs:
echo   - server.key (clave privada)
echo   - server.crt (certificado)
echo.
echo Para usar con Django:
echo   python manage.py runserver 192.168.21.189:8000 --certificate=ssl_certs\server.crt --key=ssl_certs\server.key
echo.
echo O configura nginx con los archivos en ssl_certs\
echo.
pause

