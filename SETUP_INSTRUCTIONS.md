# Exam System - Setup and Installation Guide

## Prerequisites

- Python 3.8+
- Django 3.2+
- PostgreSQL 10+ (or MySQL 5.7+)
- pip or conda

## Installation Steps

### Step 1: Verify Django Installation

```bash
# Check Django version
python -m django --version

# Should be 3.2 or higher
```

### Step 2: Update Requirements (if needed)

Add to `requirements.txt`:
```
Django>=3.2.0
django-crispy-forms>=1.13.0
reportlab>=3.6.0  # For PDF generation
```

Install:
```bash
pip install -r requirements.txt
```

### Step 3: Run Migrations

```bash
# Create/update database tables
python manage.py migrate exams

# Verify migration
python manage.py showmigrations exams
```

### Step 4: Collect Static Files

```bash
# Collect CSS, JS, images
python manage.py collectstatic --noinput
```

### Step 5: Create Superuser (if not exists)

```bash
python manage.py createsuperuser
```

### Step 6: Test Installation

```bash
# Run development server
python manage.py runserver

# Visit http://localhost:8000/admin
# Login with superuser credentials
```

### Step 7: Verify Admin Interface

1. Go to http://localhost:8000/admin
2. Look for **Exams** section
3. Check:
   - [x] Exams
   - [x] Exam Questions
   - [x] Exam Assignments

## Configuration

### Database Configuration

In `config/settings.py`:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'drevas_db',
        'USER': 'postgres',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

### Email Configuration (Optional)

For sending notifications:

```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your_email@gmail.com'
EMAIL_HOST_PASSWORD = 'your_password'
```

### Static Files Configuration

In `config/settings.py`:

```python
STATIC_URL = '/static/'
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')
MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')
```

### PDF Generation Settings

Ensure `reportlab` is installed:

```bash
pip install reportlab
```

## Verification Checklist

After installation, verify:

- [ ] Migrations applied successfully
- [ ] No database errors
- [ ] Admin interface accessible
- [ ] Exams app visible in admin
- [ ] Static files collected
- [ ] No 404 errors on pages
- [ ] Forms render correctly
- [ ] Timer works on exam page
- [ ] PDF generation works
- [ ] Database indexes created

## Common Installation Issues

### Issue: Migration Conflicts
```
Error: Conflicting migrations detected
```
**Solution:**
```bash
# Show migrations
python manage.py showmigrations exams

# Apply only exams migrations
python manage.py migrate exams
```

### Issue: Static Files Missing
```
Error: CSS/JS not loading
```
**Solution:**
```bash
# Collect static files
python manage.py collectstatic --clear --noinput
```

### Issue: Import Error
```
ImportError: No module named 'apps.exams'
```
**Solution:**
1. Check `INSTALLED_APPS` in settings.py
2. Ensure `'apps.exams.apps.ExamsConfig'` is listed
3. Run: `python manage.py check`

### Issue: Database Error
```
ProgrammingError: relation "exams_exam" does not exist
```
**Solution:**
```bash
# Apply all migrations
python manage.py migrate

# Or specific app
python manage.py migrate exams
```

## Initial Setup for Trainers

### 1. Create Training Sessions

1. Go to Drevas → Training Sessions
2. Create a session for the exam
3. Enroll students in the session

### 2. Create First Exam

1. Go to Exams → Create Exam
2. Fill in exam details
3. Add questions and sections
4. Submit

### 3. Test the System

1. Create a test exam with sample questions
2. Assign to a test student
3. Login as student and take exam
4. Verify timer works
5. Submit and check confirmation

### 4. Provide Training

- Share `QUICK_START.md` with trainers
- Show examples of good questions
- Explain best practices
- Answer questions

## Development Environment Setup

### For Local Development

1. **Clone the repository:**
   ```bash
   git clone <repository_url>
   cd drevas
   ```

2. **Create virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Create .env file:**
   ```
   DEBUG=True
   SECRET_KEY=your_secret_key
   DATABASE_URL=postgresql://user:password@localhost:5432/drevas_db
   ```

5. **Run migrations:**
   ```bash
   python manage.py migrate
   ```

6. **Create superuser:**
   ```bash
   python manage.py createsuperuser
   ```

7. **Run development server:**
   ```bash
   python manage.py runserver
   ```

8. **Access the app:**
   - App: http://localhost:8000
   - Admin: http://localhost:8000/admin

### For Testing

```bash
# Run tests
python manage.py test exams

# Run with verbose output
python manage.py test exams --verbose 2

# Run specific test
python manage.py test exams.tests.ExamTestCase.test_exam_creation
```

## Production Deployment

### Pre-Deployment Checklist

- [ ] Set `DEBUG = False` in settings
- [ ] Update `ALLOWED_HOSTS`
- [ ] Configure secret key properly
- [ ] Set up static files CDN (optional)
- [ ] Configure email backend
- [ ] Set up logging
- [ ] Configure HTTPS/SSL
- [ ] Set up database backups
- [ ] Configure firewall rules

### Deployment Commands

```bash
# 1. Collect static files
python manage.py collectstatic --noinput

# 2. Apply migrations
python manage.py migrate

# 3. Create cache tables (if using database cache)
python manage.py createcachetable

# 4. Load fixtures (if needed)
python manage.py loaddata fixtures/initial_data.json

# 5. Start application server
gunicorn config.wsgi:application --bind 0.0.0.0:8000
```

### Server Configuration

**nginx configuration example:**

```nginx
server {
    listen 80;
    server_name example.com;
    
    location /static/ {
        alias /var/www/drevas/staticfiles/;
    }
    
    location /media/ {
        alias /var/www/drevas/media/;
    }
    
    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

**gunicorn service (systemd):**

```ini
[Unit]
Description=Drevas Exam System
After=network.target

[Service]
Type=notify
User=www-data
WorkingDirectory=/var/www/drevas
ExecStart=/var/www/drevas/venv/bin/gunicorn config.wsgi:application --bind 0.0.0.0:8000
Restart=always

[Install]
WantedBy=multi-user.target
```

## Database Backup

### PostgreSQL

```bash
# Create backup
pg_dump drevas_db > drevas_backup_$(date +%Y%m%d).sql

# Restore backup
psql drevas_db < drevas_backup_20240115.sql
```

### MySQL

```bash
# Create backup
mysqldump -u root -p drevas_db > drevas_backup_$(date +%Y%m%d).sql

# Restore backup
mysql -u root -p drevas_db < drevas_backup_20240115.sql
```

## Monitoring

### Check Database

```bash
# Django shell
python manage.py shell

# Check exams
from exams.models import Exam
Exam.objects.count()

# Check questions
from exams.models import ExamQuestion
ExamQuestion.objects.count()
```

### Monitor Logs

```bash
# Django logs
tail -f logs/django.log

# Server logs
tail -f /var/log/nginx/error.log
```

### Performance Monitoring

```bash
# Check slow queries
python manage.py shell

from django.db import connection
from django.db import reset_queries
from django.conf import settings

settings.DEBUG = True
reset_queries()

# Run your query
from exams.models import Exam
list(Exam.objects.all())

# Check query count
print(f"Queries: {len(connection.queries)}")
for q in connection.queries:
    print(q)
```

## Troubleshooting

### Application Won't Start

```bash
# Check for errors
python manage.py check

# Run migrations
python manage.py migrate

# Check syntax
python -m py_compile apps/exams/*.py
```

### Database Connection Issues

```bash
# Test database connection
python manage.py dbshell

# Check database user permissions
python manage.py migrate --plan
```

### Performance Issues

```bash
# Check database queries
python manage.py debugsqlshell

# Analyze slow queries
EXPLAIN ANALYZE SELECT * FROM exams_exam;
```

## Support

For issues:

1. Check error logs
2. Review troubleshooting section above
3. Check Django documentation: https://docs.djangoproject.com/
4. Review application documentation in this repo
5. Contact system administrator

## Next Steps

After installation:

1. ✅ [Read Quick Start Guide](QUICK_START.md)
2. ✅ [Read User Guide](EXAM_SYSTEM_GUIDE.md)
3. ✅ Create first exam
4. ✅ Test as student
5. ✅ Train other trainers

## Additional Resources

- Django Documentation: https://docs.djangoproject.com/
- PostgreSQL Documentation: https://www.postgresql.org/docs/
- Nginx Documentation: https://nginx.org/en/docs/

---

**Installation Complete!** Your Exam System is ready to use.

For questions, see the documentation files or contact support.

---

**Last Updated**: January 2024  
**Version**: 1.0
