import os

from celery import Celery
from celery.schedules import crontab


os.environ.setdefault(
    'DJANGO_SETTINGS_MODULE',
    'NewsPaper.settings'
)

app = Celery('NewsPaper')

app.config_from_object(
    'django.conf:settings',
    namespace='CELERY'
)

app.autodiscover_tasks()


app.conf.beat_schedule = {
    'weekly_digest_every_monday': {
        'task': 'news.tasks.send_weekly_digest_task',
        'schedule': crontab(
            day_of_week='monday',
            hour=8,
            minute=0,
        ),
    },
}