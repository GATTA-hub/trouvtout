from pathlib import Path
import os

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = "django-insecure-quincaillerie-secret"

DEBUG = True

ALLOWED_HOSTS = ["127.0.0.1", "localhost", ".ngrok-free.dev"]

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    'django.contrib.humanize',
    "panier",
    "product",
    "commande",
    "paiement",
    'client',
    'widget_tweaks',
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "quincaillerie.urls"

# settings.py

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
                # ✅ Ajout du context processor du panier
                'panier.context_processors.cart_context',
            ],
        },
    },
]
WSGI_APPLICATION = "quincaillerie.wsgi.application"


#DATABASES = {
#     'default': {
#         'ENGINE': 'django.db.backends.sqlite3',  # moteur SQLite
#         'NAME': BASE_DIR / 'db.sqlite3',          # fichier de base de données dans ton projet
#}
# }


# DATABASES = {
#      'default': {
#         'ENGINE': 'django.db.backends.mysql',  # moteur SQLite
#         'NAME':'trouvtout',  
#         'USER': 'root',
#         'PASSWORD': '',
#         'HOST': 'localhost',
#         'PORT': 3306
#     }
#  }


DATABASES = {
     'default': {
        'ENGINE': 'django.db.backends.mysql',  # moteur SQLite
        'NAME':'trouvtout',  
        'USER': 'root',
        'PASSWORD': '',
        'HOST': 'localhost',
        'PORT': 3306
    }
 }



AUTH_PASSWORD_VALIDATORS = []

LANGUAGE_CODE = "fr-fr"

TIME_ZONE = 'Africa/Abidjan'

USE_I18N = True
USE_TZ = True
# ================= STATIC FILES =================

STATIC_URL = "/static/"

# Dossier principal où tu mets tes images, CSS, JS
STATICFILES_DIRS = [
    BASE_DIR / "static",
]

# Dossier utilisé uniquement en production (collectstatic)
STATIC_ROOT = BASE_DIR / "staticfiles"


# ================= MEDIA FILES =================

MEDIA_URL = "/media/"
MEDIA_ROOT = BASE_DIR / "media"

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
LOGIN_REDIRECT_URL = 'product_list'
LOGOUT_REDIRECT_URL = '/'
LOGIN_REDIRECT_URL = '/'
MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')

# EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
# EMAIL_HOST = 'smtp.gmail.com'
# EMAIL_PORT = 587
# EMAIL_USE_TLS = True
# EMAIL_HOST_USER = 'p03450577@gmail.com'
# EMAIL_HOST_PASSWORD = 'ayszhxegolihcgoh'
# DEFAULT_FROM_EMAIL = 'p03450577@gmail.com'

# settings.py
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'

EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True

EMAIL_HOST_USER = 'p03450577@gmail.com'
EMAIL_HOST_PASSWORD = 'ngeydhylpbqmpcey'

DEFAULT_FROM_EMAIL = EMAIL_HOST_USER
ADMIN_EMAIL = "p03450577@gmail.com"






