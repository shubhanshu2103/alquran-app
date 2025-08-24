# Admin Performance Optimization Settings
# Add these to your local.py or production.py settings

# Database optimization
DATABASES = {
    'default': {
        # ... your existing database config ...
        'OPTIONS': {
            'init_command': "SET sql_mode='STRICT_TRANS_TABLES'",
            'charset': 'utf8mb4',
            # Connection pooling
            'CONN_MAX_AGE': 60,
        }
    }
}

# Cache configuration for better performance
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.redis.RedisCache',
        'LOCATION': 'redis://127.0.0.1:6379/1',
        'TIMEOUT': 300,
        'OPTIONS': {
            'CLIENT_CLASS': 'django_redis.client.DefaultClient',
        }
    }
}

# Session engine for better performance
SESSION_ENGINE = 'django.contrib.sessions.backends.cached_db'

# Static files optimization
STATICFILES_STORAGE = 'django.contrib.staticfiles.storage.ManifestStaticFilesStorage'

# Admin pagination
DATA_UPLOAD_MAX_NUMBER_FIELDS = 10240

# Django admin optimizations
ADMIN_REORDER = (
    # Group related models together
    {
        'app': 'alquran',
        'label': 'Al-Quran Data',
        'models': (
            'alquran.Surah',
            'alquran.Verse',
            'alquran.Theme',
            'alquran.Bookmark',
        )
    },
)

# Logging configuration for debugging slow queries
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
        },
    },
    'loggers': {
        'django.db.backends': {
            'handlers': ['console'],
            'level': 'DEBUG' if DEBUG else 'INFO',
        },
    },
}

# If you want to track slow queries in development
if DEBUG:
    INTERNAL_IPS = [
        '127.0.0.1',
        'localhost',
    ]

    # Add django-debug-toolbar to INSTALLED_APPS if not already added
    # INSTALLED_APPS += ['debug_toolbar']

    # Add debug toolbar middleware
    # MIDDLEWARE += ['debug_toolbar.middleware.DebugToolbarMiddleware']
