# Build paths inside the project like this: os.path.join(BASE_DIR, ...)
import os
from datetime import datetime, timedelta

BASE_DIR = os.path.dirname(os.path.dirname(__file__))

SECRET_KEY= "I'll stop wearing black when they make a darker color. Celestial!"

DEBUG = False

TEMPLATE_DEBUG = False

ALLOWED_HOSTS = ['*']
#ALLOWED_HOSTS="companion.thousandroads.net"

CSRF_COOKIE_SECURE=True

SESSION_COOKIE_SECURE=True

# Application definition

INSTALLED_APPS = (
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'django.contrib.humanize',
    'forum',
    'awards',
    'reviewblitz'
)

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
    'forum.views.UnverifiedUserMiddleware',
]

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.template.context_processors.static',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
                'forum.context_processors.forum_identity',
                'forum.context_processors.enabled_apps',
                'forum.context_processors.verification_method',
                'reviewblitz.context_processors.current_blitz'
            ],
        },
    },
]

ROOT_URLCONF = 'fanficforum.urls'

WSGI_APPLICATION = 'fanficforum.wsgi.application'

AUTH_USER_MODEL = 'forum.User'

LOGIN_REDIRECT_URL = 'home'

LOGIN_URL = 'login'

FORUM_NAME = "Thousand Roads"
FORUM_URL = "forums.thousandroads.net/"
VALID_FIC_FORUMS=('/forums/fanfiction.4/',)

ENABLED_APPS = ['reviewblitz']

FORUM_API_KEY = "JDFAaIGQrQ5nkMvnO0i6vJK4fElJlIIf"


# Forum awards settings

MIN_YEAR = 2008

MAX_YEAR = int(os.environ.get('MAX_YEAR', datetime.utcnow().year - 1))

SYSTEM_START_YEAR = 2014

YEAR = int(os.environ.get('YEAR', MAX_YEAR))

def parse_environ_date(key):
    environ_date = os.environ.get(key, None)
    return datetime.strptime(environ_date, '%Y-%m-%d') if environ_date is not None else None

NOMINATION_START = parse_environ_date('NOMINATION_START')
VOTING_START = parse_environ_date('VOTING_START')
VOTING_END = parse_environ_date('VOTING_END')

DISCUSSION_THREAD = os.environ.get('DISCUSSION_THREAD', '')
NOMINATION_THREAD = os.environ.get('NOMINATION_THREAD', '')
VOTING_THREAD = os.environ.get('VOTING_THREAD', '')
RESULTS_THREAD = os.environ.get('RESULTS_THREAD', '')

MAX_FIC_NOMINATIONS = int(os.environ.get('MAX_FIC_NOMINATIONS', 5))
MAX_PERSON_NOMINATIONS = int(os.environ.get('MAX_PERSON_NOMINATIONS', 6))
MIN_DIFFERENT_NOMINATIONS = int(os.environ.get('MIN_DIFFERENT_NOMINATIONS', 4))


# Database

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': os.path.join(BASE_DIR, 'db.sqlite3'),
    }
}

# Internationalization

LANGUAGE_CODE = 'en-us'

TIME_ZONE = 'UTC'

USE_I18N = True

USE_L10N = True

USE_TZ = True


# Parse database configuration from $DATABASE_URL
import dj_database_url
dbconfig  = dj_database_url.config()
if dbconfig:
    DATABASES['default'] =  dbconfig

# Honor the 'X-Forwarded-Proto' header for request.is_secure()
SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')

# Static asset configuration
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STATIC_ROOT = 'staticfiles'
STATIC_URL = '/static/'

STATICFILES_DIRS = (
    os.path.join(BASE_DIR, 'static'),
)

environ_debug = os.environ.get('DJANGO_DEBUG')
if environ_debug is not None:
    DEBUG = bool(int(environ_debug))
    TEMPLATE_DEBUG = DEBUG

# More security settings, I guess

SECURE_CONTENT_TYPE_NOSNIFF = True

SECURE_BROWSER_XSS_FILTER = True

SECURE_SSL_REDIRECT = True

X_FRAME_OPTIONS = 'DENY'

LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'file': {
            'level': 'DEBUG',
            'class': 'logging.FileHandler',
            'filename': '/home/arceus/thousandroads-companion/debug.log',
        },
    },
    'loggers': {
        'django': {
            'handlers': ['file'],
            'level': 'DEBUG',
            'propagate': True,
        },
    },
}

# Upgrading to Django 3.2 makes this required
DEFAULT_AUTO_FIELD='django.db.models.BigAutoField'

# Import local settings overrides if they exist
try:
    from fanficforum.local_settings import *
except ImportError as e:
    pass
