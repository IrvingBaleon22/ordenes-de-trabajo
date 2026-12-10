# Configuración local para desarrollo
# Este archivo sobrescribe la configuración de settings.py

import os
from pathlib import Path

# Definir BASE_DIR para usar en configuraciones locales
BASE_DIR = Path(__file__).resolve().parent.parent

# Base de datos en subdirectorio del proyecto (para evitar problemas de espacio)
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': os.path.join(BASE_DIR, 'database', 'db.sqlite3'),
    }
}

# Configuración de desarrollo
DEBUG = True
ALLOWED_HOSTS = ['localhost', '127.0.0.1', '192.168.21.189', '192.168.0.17', '0.0.0.0']

# Configuración de archivos estáticos y media
STATIC_URL = '/static/'
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')

MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')

# Configuración de sesiones
SESSION_ENGINE = 'django.contrib.sessions.backends.db'
SESSION_COOKIE_AGE = 86400  # 24 horas

# Configuración de CSRF
CSRF_TRUSTED_ORIGINS = [
    'http://localhost:8000',
    'http://127.0.0.1:8000',
    'http://192.168.21.189:8000',
    'http://192.168.0.17:8000',
    'https://localhost:8000',
    'https://127.0.0.1:8000',
    'https://192.168.21.189:8000',
    'https://192.168.0.17:8000',
]
