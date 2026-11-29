import os

from celery import Celery


os.environ.setdefault(
    'DJANGO_SETTINGS_MODULE',
    'motoriders_bg.settings',
)

app = Celery('motoriders_bg')

app.config_from_object(
    'django.conf:settings',
    namespace='CELERY',
)

app.autodiscover_tasks()