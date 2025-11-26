import os
import environ
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = "+)k6wov9xscwm7qtk+cqu%u*7=vp@^=trwh8&uo+w#e*oq#*32"
DEBUG = True

# Настройки HTTPS/SSL
SECURE_SSL_REDIRECT = False
SESSION_COOKIE_SECURE = False
CSRF_COOKIE_SECURE = False
SECURE_HSTS_SECONDS = 0  # 1 год
SECURE_HSTS_INCLUDE_SUBDOMAINS = False
SECURE_HSTS_PRELOAD = False

ALLOWED_HOSTS = ['formy.pythonanywhere.com', '127.0.0.1', 'localhost']

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "sslserver",    
    "core.apps.CoreConfig",  # наше приложение
]

AUTH_USER_MODEL = 'core.CustomUser'

LOGIN_REDIRECT_URL = 'dashboard'     # после login → на dashboard
LOGOUT_REDIRECT_URL = 'public_home'        # после logout → на страницу входа
LOGIN_URL = 'login'

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "discrete_math_edu.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates",                 
                BASE_DIR / "core" / "templates",],      # каталоги шаблонов
        "APP_DIRS": True,                      # поиск в core/templates/
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "core.context_processors.breadcrumbs",
                'core.context_processors.roles',
                'core.context_processors.submissions_count', 
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "discrete_math_edu.wsgi.application"

env = environ.Env()
environ.Env.read_env(os.path.join(BASE_DIR, '.env'))

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': os.getenv('PGDATABASE', 'formy$dmedu'),           # имя БД
        'USER': os.getenv('PGUSER', 'formy'),          # пользователь
        'PASSWORD': os.getenv('PGPASSWORD', ''),  # пароль
        'HOST': os.getenv('PGHOST', 'localhost'),           # адрес сервера
        'PORT': os.getenv('PGPORT', '3306'),                # порт
        'OPTIONS': {'charset': 'utf8mb4',
                    'init_command': "SET sql_mode='STRICT_TRANS_TABLES'",},
    }
}

AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

LANGUAGE_CODE = "ru-ru"
TIME_ZONE = "Europe/Moscow"
USE_I18N = True
USE_TZ = True

STATIC_URL = '/static/'                    # URL для статики
STATICFILES_DIRS = [                        # дополнительные директории со статикой
    BASE_DIR / "static",                    # ваша папка static/
]
STATIC_ROOT = BASE_DIR / "static_root"      # папка для collectstatic (production)

MEDIA_URL = "/media/"
MEDIA_ROOT = os.path.join(BASE_DIR, "media")

os.makedirs(os.path.join(MEDIA_ROOT, 'reports'), exist_ok=True)

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"
DEFAULT_FROM_EMAIL = "noreply@dmedu.local"
ADMINS = [("Admin", "admin@example.com")]

# Production security settings
if not DEBUG:
    # HTTPS settings
    SECURE_SSL_REDIRECT = False
    SESSION_COOKIE_SECURE = False
    CSRF_COOKIE_SECURE = False
    SECURE_HSTS_SECONDS = 0  # 1 year
    SECURE_HSTS_INCLUDE_SUBDOMAINS = False
    SECURE_HSTS_PRELOAD = False

    # Other security settings
    SECURE_BROWSER_XSS_FILTER = False
    SECURE_CONTENT_TYPE_NOSNIFF = False
    X_FRAME_OPTIONS = 'DENY'
