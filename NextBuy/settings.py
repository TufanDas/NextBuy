from pathlib import Path
from decouple import config


# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve(strict=True).parent.parent


# Quick-start development settings - unsuitable for production
# See https://docs.djangoproject.com/en/3.1/howto/deployment/checklist/

# SECURITY WARNING: keep the secret key used in production secret!

# SECRET_KEY = 'x*xhwhi=!__f6!ic%o&%#mfd=rh9&=@0!ydlot8-n^me-8g*t+'
SECRET_KEY = config('SECRET_KEY')

# SECURITY WARNING: don't run with debug turned on in production!
# DEBUG = True
DEBUG = config('DEBUG',default=True, cast=bool)

ALLOWED_HOSTS = []


# Application definition
SITE_ID = 1

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    
    # OAUTH
    'allauth',
    'allauth.account',
    'allauth.socialaccount',
    'allauth.socialaccount.providers.google',

    'category',
    'accounts',
    'store',
    'carts',
    'ORM',
    'orders',
    'super_admin',

    'rest_framework',
    'book_api',

    
    # fake admin honeypot 
    'admin_honeypot',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    # ...
    'django_session_timeout.middleware.SessionTimeoutMiddleware',
    # ...
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    
    # oauth middleware
    'allauth.account.middleware.AccountMiddleware',
    
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

# SESSION_EXPIRE_SECONDS = 3600  # 1 hour
SESSION_EXPIRE_SECONDS = 60  # 60 seconds for testing purposes
SESSION_EXPIRE_AFTER_LAST_ACTIVITY = True
SESSION_TIMEOUT_REDIRECT = '/user-login/'  

ROOT_URLCONF = 'NextBuy.urls'


CACHES = {
    "default": {
        "BACKEND": "django.core.cache.backends.locmem.LocMemCache",
        "LOCATION": "unique-snowflake",
    }
}

# CACHES = {
#     "default": {
#         "BACKEND": "django_redis.cache.RedisCache",
#         "LOCATION": "redis://127.0.0.1:6379/1",
#     }
# }


TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': ['templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
                'category.context_processors.menu_links',
                'carts.context_processors.counter'
            ],
        },
    },
]

WSGI_APPLICATION = 'NextBuy.wsgi.application'

AUTH_USER_MODEL = 'accounts.Account'

# Database
# https://docs.djangoproject.com/en/3.1/ref/settings/#databases

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'NextBuy',
        # 'NAME': 'NextBuyNew',
        'USER': 'postgres',
        'PASSWORD': '2024',
        'HOST': 'localhost',  
        'PORT': '5432',
    }
}

# Password validation
# https://docs.djangoproject.com/en/3.1/ref/settings/#auth-password-validators

AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


# Internationalization
# https://docs.djangoproject.com/en/3.1/topics/i18n/

LANGUAGE_CODE = 'en-us'

TIME_ZONE = 'UTC'

USE_I18N = True

USE_L10N = True

USE_TZ = True


# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/3.1/howto/static-files/

STATIC_URL = '/static/'

# Folder where Django will collect static files (for deployment/production)
STATIC_ROOT = BASE_DIR / "staticfiles"

# Folder(s) where your static source files live (for development)
STATICFILES_DIRS = [
    BASE_DIR / "static",
]


# media files configurations
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / "media"

from django.contrib.messages import constants as messages
MESSAGE_TAGS = {
    messages.ERROR: "danger",
}

# # SMTT configurations
# EMAIL_HOST = 'smtp.gmail.com'
EMAIL_HOST=config('EMAIL_HOST') 

# EMAIL_PORT = 587
EMAIL_PORT=config('EMAIL_PORT', cast=int)

# EMAIL_HOST_USER = 'dtufan38@gmail.com'
EMAIL_HOST_USER = config('EMAIL_HOST_USER', default="localhost")
 
# EMAIL_HOST_PASSWORD = 'skwd gdjr wxvu rjlc'
EMAIL_HOST_PASSWORD = config('EMAIL_HOST_PASSWORD')

# EMAIL_USE_TLS = True
EMAIL_USE_TLS =config('EMAIL_USE_TLS', cast=bool)


# OAUTH
LOGIN_REDIRECT_URL = '/'
LOGOUT_REDIRECT_URL = '/'

ACCOUNT_EMAIL_REQUIRED = True
ACCOUNT_AUTHENTICATION_METHOD = 'email'
ACCOUNT_EMAIL_VERIFICATION = 'none'



# CONTACT US DETAIS 
DEFAULT_FROM_EMAIL = "noreply@yourdomain.com"
CONTACT_FORM_RECEIVER_EMAIL = "dtufan38@gmail.com"

# For local testing, prints emails to the console instead of sending them:
EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"

# For production with Gmail SMTP, use something like:
# EMAIL_BACKEND = "django.core.mail.backends.smtp.EmailBackend"
# EMAIL_HOST = "smtp.gmail.com"
# EMAIL_PORT = 587
# EMAIL_USE_TLS = True
# EMAIL_HOST_USER = "your-email@gmail.com"
# EMAIL_HOST_PASSWORD = "your-app-password"   # use a Gmail App Password, not your real password