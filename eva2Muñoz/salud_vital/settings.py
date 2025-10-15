from pathlib import Path
import os

# --- BASE DIRECTORIES ---
BASE_DIR = Path(__file__).resolve().parent.parent

# --- SECRET KEY ---
SECRET_KEY = os.getenv('DJANGO_SECRET_KEY', 'generate_your_own_key_here')  # Mejor manejar esto con una variable de entorno

# --- DEBUG MODE ---
DEBUG = os.getenv('DJANGO_DEBUG', 'True') == 'True'  # Usa una variable de entorno para cambiar entre desarrollo y producción

# --- ALLOWED HOSTS ---
ALLOWED_HOSTS = ['localhost', '127.0.0.1', 'your_domain.com']  # Configura bien esto para producción

# --- APPS INSTALADAS ---
INSTALLED_APPS = [
    # Django apps
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    
    # Mi app
    'clinica',
    
    # Third-party apps
    'rest_framework',
    'django_filters',
    'drf_spectacular',
    'drf_spectacular_sidecar',
]

# --- MIDDLEWARE ---
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

# --- ROOT URL CONFIG ---
ROOT_URLCONF = 'salud_vital.urls'

# --- TEMPLATES CONFIGURATION ---
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

# --- WSGI APPLICATION ---
WSGI_APPLICATION = 'salud_vital.wsgi.application'

# --- DATABASE CONFIGURATION ---
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'saludvital',       # Nombre de tu base de datos
        'USER': os.getenv('DB_USER', 'postgres'),  # Usar variables de entorno para mayor seguridad
        'PASSWORD': os.getenv('DB_PASSWORD', '1234'),  # No almacenar contraseñas en el código
        'HOST': 'localhost',        # Dirección del servidor de base de datos
        'PORT': '5432',             # Puerto de PostgreSQL (por defecto)
    }
}

# --- CONFIGURACIÓN DRF Y FILTROS ---
REST_FRAMEWORK = {
    'DEFAULT_SCHEMA_CLASS': 'drf_spectacular.openapi.AutoSchema',
    'DEFAULT_FILTER_BACKENDS': ['django_filters.rest_framework.DjangoFilterBackend'],
}

# --- DOCUMENTACIÓN AUTOMÁTICA ---
SPECTACULAR_SETTINGS = {
    'TITLE': 'API Clínica Salud Vital',
    'DESCRIPTION': 'Sistema de gestión médica con pacientes, médicos, especialidades y consultas.',
    'VERSION': '2.0.0',
}

# --- STATIC FILES CONFIGURATION ---
STATIC_URL = '/static/'
STATICFILES_DIRS = [BASE_DIR / 'static']

# --- MEDIA FILES CONFIGURATION ---
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

# --- DEFAULT AUTO FIELD ---
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
