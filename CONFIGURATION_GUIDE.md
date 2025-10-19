# Exam System - Configuration Guide

Detailed configuration options for customizing the Drevas Exam System.

## Django Settings Configuration

Add these settings to `config/settings.py`:

### Basic Application Setup

```python
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    
    # Third-party apps
    'crispy_forms',
    
    # Your apps
    'apps.core',
    'apps.drevas',
    'apps.exams',  # ← Add this
    'apps.marking',
]
```

### Database Configuration

#### PostgreSQL (Recommended for Production)

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'drevas_db',
        'USER': 'postgres',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '5432',
        'CONN_MAX_AGE': 600,
        'ATOMIC_REQUESTS': True,
    }
}
```

#### MySQL

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'drevas_db',
        'USER': 'root',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

#### SQLite (Development Only)

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}
```

### Static Files Configuration

```python
# Static files (CSS, JavaScript, Images)
STATIC_URL = '/static/'
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')

# Additional static file locations
STATICFILES_DIRS = [
    os.path.join(BASE_DIR, 'static'),
]

# Media files (User uploads)
MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')

# Static files storage (use WhiteNoise in production)
STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'
```

### Email Configuration (Optional)

#### Gmail (with App Password)

```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your_email@gmail.com'
EMAIL_HOST_PASSWORD = 'your_app_password'
DEFAULT_FROM_EMAIL = 'noreply@drevas.com'
```

#### Custom SMTP Server

```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'mail.example.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'noreply@example.com'
EMAIL_HOST_PASSWORD = 'your_password'
DEFAULT_FROM_EMAIL = 'noreply@example.com'
```

#### Development (Console Backend)

```python
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
```

### Session Configuration

```python
# Session settings
SESSION_ENGINE = 'django.contrib.sessions.backends.db'
SESSION_COOKIE_AGE = 86400 * 7  # 1 week
SESSION_COOKIE_SECURE = True  # Only send over HTTPS
SESSION_COOKIE_HTTPONLY = True
CSRF_COOKIE_SECURE = True
CSRF_COOKIE_HTTPONLY = True
```

### Cache Configuration

#### Redis Cache (Production)

```python
CACHES = {
    'default': {
        'BACKEND': 'django_redis.cache.RedisCache',
        'LOCATION': 'redis://127.0.0.1:6379/1',
        'OPTIONS': {
            'CLIENT_CLASS': 'django_redis.client.DefaultClient',
            'CONNECTION_POOL_KWARGS': {'max_connections': 50}
        }
    }
}
```

#### Database Cache

```python
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.db.DatabaseCache',
        'LOCATION': 'my_cache_table',
    }
}
```

### Logging Configuration

```python
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'verbose': {
            'format': '{levelname} {asctime} {module} {process:d} {thread:d} {message}',
            'style': '{',
        },
        'simple': {
            'format': '{levelname} {asctime} {message}',
            'style': '{',
        },
    },
    'filters': {
        'require_debug_true': {
            '()': 'django.utils.log.RequireDebugTrue',
        },
        'require_debug_false': {
            '()': 'django.utils.log.RequireDebugFalse',
        },
    },
    'handlers': {
        'console': {
            'level': 'INFO',
            'class': 'logging.StreamHandler',
            'formatter': 'simple',
        },
        'file': {
            'level': 'WARNING',
            'class': 'logging.handlers.RotatingFileHandler',
            'filename': os.path.join(BASE_DIR, 'logs', 'django.log'),
            'maxBytes': 1024 * 1024 * 15,  # 15MB
            'backupCount': 10,
            'formatter': 'verbose',
        },
    },
    'loggers': {
        'django': {
            'handlers': ['console', 'file'],
            'level': 'INFO',
            'propagate': False,
        },
        'exams': {
            'handlers': ['console', 'file'],
            'level': 'INFO',
            'propagate': False,
        },
    },
}

# Create logs directory
import os
logs_dir = os.path.join(BASE_DIR, 'logs')
if not os.path.exists(logs_dir):
    os.makedirs(logs_dir)
```

### Security Settings (Production)

```python
# Security settings
DEBUG = False
ALLOWED_HOSTS = ['yourdomain.com', 'www.yourdomain.com']

# HTTPS
SECURE_SSL_REDIRECT = True
SECURE_HSTS_SECONDS = 31536000
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD = True

# Security headers
SECURE_CONTENT_SECURITY_POLICY = {
    'DEFAULT_SRC': ("'self'",),
    'SCRIPT_SRC': ("'self'", "'unsafe-inline'", "cdn.jsdelivr.net"),
    'STYLE_SRC': ("'self'", "'unsafe-inline'", "fonts.googleapis.com"),
    'FONT_SRC': ("'self'", "fonts.gstatic.com"),
}

# CORS settings (if needed)
CORS_ALLOWED_ORIGINS = [
    "https://yourdomain.com",
]

# Password validation
AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
        'OPTIONS': {
            'min_length': 8,
        }
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]
```

### Exam System Specific Settings

```python
# Exam configuration
EXAM_CONFIG = {
    # Maximum exam duration in minutes
    'MAX_DURATION': 480,  # 8 hours
    
    # Minimum exam duration in minutes
    'MIN_DURATION': 5,
    
    # Maximum questions per exam
    'MAX_QUESTIONS': 500,
    
    # Maximum marks per question
    'MAX_MARKS_PER_QUESTION': 100,
    
    # PDF generation settings
    'PDF_GENERATOR': 'exams.utils.generate_exam_paper_pdf',
    'PDF_TIMEOUT': 30,  # seconds
    
    # File upload settings
    'UPLOAD_LIMIT': 5 * 1024 * 1024,  # 5MB
    
    # Timer warning thresholds (minutes)
    'TIMER_WARNING_1': 5,   # First warning
    'TIMER_WARNING_2': 1,   # Final warning
    
    # Enable features
    'ENABLE_PDF_GENERATION': True,
    'ENABLE_EMAIL_NOTIFICATIONS': False,
    'ENABLE_AUTO_GRADING': False,
}
```

## Environment Variables

Create a `.env` file for sensitive settings:

```env
# Django
DEBUG=False
SECRET_KEY=your_very_secret_key_here
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com

# Database
DATABASE_URL=postgresql://user:password@localhost:5432/drevas_db

# Email
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_HOST_USER=your_email@gmail.com
EMAIL_HOST_PASSWORD=your_app_password

# AWS (for static files CDN)
AWS_ACCESS_KEY_ID=your_aws_key
AWS_SECRET_ACCESS_KEY=your_aws_secret
AWS_STORAGE_BUCKET_NAME=your_bucket_name

# Redis
REDIS_URL=redis://localhost:6379/0
```

Load these in settings.py:

```python
import os
from dotenv import load_dotenv

load_dotenv()

SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key')
DEBUG = os.getenv('DEBUG', 'True') == 'True'
ALLOWED_HOSTS = os.getenv('ALLOWED_HOSTS', 'localhost').split(',')

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': os.getenv('DB_NAME', 'drevas_db'),
        'USER': os.getenv('DB_USER', 'postgres'),
        'PASSWORD': os.getenv('DB_PASSWORD', ''),
        'HOST': os.getenv('DB_HOST', 'localhost'),
        'PORT': os.getenv('DB_PORT', '5432'),
    }
}
```

## Requirements.txt

Add these dependencies:

```txt
Django>=3.2.0,<4.0
psycopg2-binary>=2.9.0
django-crispy-forms>=1.13.0
reportlab>=3.6.0
Pillow>=8.0.0
python-decouple>=3.5
python-dotenv>=0.19.0
django-redis>=5.2.0
gunicorn>=20.1.0
whitenoise>=5.3.0
```

Install:

```bash
pip install -r requirements.txt
```

## URL Configuration

Add to `config/urls.py`:

```python
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('exams/', include('apps.exams.urls')),
    path('', include('apps.core.urls')),
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
```

## Admin Site Configuration

Customize Django admin in `config/settings.py`:

```python
# Admin site customization
admin.site.site_header = "Drevas Training Administration"
admin.site.site_title = "Drevas Admin"
admin.site.index_title = "Welcome to Drevas Admin"
```

## Template Settings

```python
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [os.path.join(BASE_DIR, 'templates')],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
                # Add custom context processor if needed
                'apps.core.context_processors.organization',
            ],
        },
    },
]
```

## MIME Types Configuration

```python
# Additional MIME types
MIMETYPES = {
    '.pdf': 'application/pdf',
    '.xlsx': 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
    '.docx': 'application/vnd.openxmlformats-officedocument.wordprocessingml.document',
}
```

## Development vs Production

### Development Settings

```python
if DEBUG:
    # Development-specific settings
    INSTALLED_APPS += ['django_extensions']
    
    # Debug toolbar
    INSTALLED_APPS += ['debug_toolbar']
    MIDDLEWARE += ['debug_toolbar.middleware.DebugToolbarMiddleware']
    INTERNAL_IPS = ['127.0.0.1']
    
    # Email to console
    EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
```

### Production Settings

```python
else:
    # Production-specific settings
    SECURE_SSL_REDIRECT = True
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True
    
    # Use CDN for static files
    STATIC_URL = 'https://cdn.example.com/static/'
    
    # Sentry error tracking
    import sentry_sdk
    from sentry_sdk.integrations.django import DjangoIntegration
    
    sentry_sdk.init(
        dsn="your-sentry-dsn",
        integrations=[DjangoIntegration()],
        traces_sample_rate=0.1,
    )
```

## Performance Tuning

### Database

```python
# Connection pooling
DATABASES = {
    'default': {
        ...
        'CONN_MAX_AGE': 600,
        'ATOMIC_REQUESTS': True,
        'OPTIONS': {
            'connect_timeout': 10,
        }
    }
}
```

### Caching

```python
# Cache templates
TEMPLATES = [
    {
        'OPTIONS': {
            'loaders': [
                ('django.template.loaders.cached.Loader', [
                    'django.template.loaders.filesystem.Loader',
                    'django.template.loaders.app_directories.Loader',
                ]),
            ],
        },
    }
]
```

### Database Query Optimization

```python
# Use select_related and prefetch_related appropriately
# See views.py for examples
```

## Testing Configuration

```python
if 'test' in sys.argv:
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.sqlite3',
            'NAME': ':memory:',
        }
    }
    
    PASSWORD_HASHERS = [
        'django.contrib.auth.hashers.MD5PasswordHasher',
    ]
    
    EMAIL_BACKEND = 'django.core.mail.backends.locmem.EmailBackend'
```

## Troubleshooting Configuration Issues

### Issue: Static files not loading

**Solution:**
```bash
python manage.py collectstatic --clear --noinput
```

### Issue: Database connection failing

**Solution:**
```bash
python manage.py dbshell
python manage.py migrate --plan
```

### Issue: Email not sending

**Solution:**
```python
# Test email
from django.core.mail import send_mail

send_mail(
    'Subject',
    'Message',
    'from@example.com',
    ['to@example.com'],
    fail_silently=False,
)
```

---

**For detailed setup, see `SETUP_INSTRUCTIONS.md`**
