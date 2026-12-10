@echo off
REM Script de despliegue completo para producción con SSL
REM Ejecutar como administrador

echo ========================================
echo DESPLIEGUE COMPLETO CON SSL
echo ========================================

REM Verificar si estamos en el directorio correcto
if not exist "manage.py" (
    echo ERROR: No se encuentra manage.py. Ejecuta este script desde la raíz del proyecto Django.
    pause
    exit /b 1
)

echo.
echo [1/6] Generando certificados SSL...
echo ========================================
call generate_ssl_cert.bat
if %errorlevel% neq 0 (
    echo ERROR: Falló la generación de certificados SSL
    pause
    exit /b 1
)

echo.
echo [2/6] Instalando dependencias...
echo ========================================
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo ERROR: Falló la instalación de dependencias
    pause
    exit /b 1
)

echo.
echo [3/6] Ejecutando migraciones...
echo ========================================
python manage.py makemigrations
python manage.py migrate
if %errorlevel% neq 0 (
    echo ERROR: Fallaron las migraciones
    pause
    exit /b 1
)

echo.
echo [4/6] Recolectando archivos estáticos...
echo ========================================
python manage.py collectstatic --no-input
if %errorlevel% neq 0 (
    echo ERROR: Falló la recolección de archivos estáticos
    pause
    exit /b 1
)

echo.
echo [5/6] Creando superusuario (opcional)...
echo ========================================
echo Creando superusuario para acceso administrativo...
python manage.py createsuperuser --noinput --username admin --email admin@iuisa.com.mx
if %errorlevel% neq 0 (
    echo Advertencia: No se pudo crear superusuario automáticamente
    echo Puedes crearlo manualmente con: python manage.py createsuperuser
)

echo.
echo [6/6] Iniciando servicios con Docker...
echo ========================================
echo Iniciando aplicación con SSL habilitado...
docker-compose up -d --build
if %errorlevel% neq 0 (
    echo ERROR: Falló el inicio de Docker Compose
    pause
    exit /b 1
)

echo.
echo ========================================
echo ¡DESPLIEGUE COMPLETADO EXITOSAMENTE!
echo ========================================
echo.
echo Aplicación disponible en:
echo   HTTPS: https://192.168.21.189
echo   HTTP:  http://192.168.21.189:5085 (desarrollo)
echo.
echo Servicios Docker ejecutándose:
echo   - appseed_app: Aplicación Django
echo   - nginx: Servidor web con SSL
echo.
echo Para verificar:
echo   docker-compose ps
echo   docker-compose logs
echo.
echo Para detener: docker-compose down
echo.
pause
