"""
Celery configuration for recipe project.
"""
import os
from celery import Celery
from celery.schedules import crontab

# Set default Django settings module
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings.local')

app = Celery('recipe')

# Using a string here means the worker doesn't have to serialize
# the configuration object to child processes.
app.config_from_object('django.conf:settings', namespace='CELERY')

# Load task modules from all registered Django apps.
app.autodiscover_tasks()

# Celery Beat schedule
app.conf.beat_schedule = {
    'warm-cache-popular-recipes': {
        'task': 'apps.recipes.tasks.warm_cache_popular_recipes',
        'schedule': crontab(minute='*/30'),  # Every 30 minutes
    },
    'cleanup-old-images': {
        'task': 'apps.recipes.tasks.cleanup_old_unused_images',
        'schedule': crontab(hour=2, minute=0),  # Daily at 2 AM
    },
}

@app.task(bind=True, ignore_result=True)
def debug_task(self):
    print(f'Request: {self.request!r}')
