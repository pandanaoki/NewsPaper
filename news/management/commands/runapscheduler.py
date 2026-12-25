from datetime import timedelta

from django.conf import settings
from django.core.management.base import BaseCommand
from django.utils import timezone

from apscheduler.schedulers.blocking import BlockingScheduler
from apscheduler.triggers.cron import CronTrigger

from django_apscheduler.jobstores import DjangoJobStore

from news.tasks import (
    send_weekly_digest,
    delete_old_job_executions,
)


class Command(BaseCommand):
    help = 'Запуск планировщика задач News Portal'

    def add_arguments(self, parser):
        parser.add_argument(
            '--run-now',
            action='store_true',
            help='Выполнить рассылку сразу после запуска',
        )

    def handle(self, *args, **options):

        scheduler = BlockingScheduler(
            timezone=settings.TIME_ZONE
        )

        scheduler.add_jobstore(
            DjangoJobStore(),
            'default'
        )

        digest_options = {}

        if options['run_now']:
            digest_options['next_run_time'] = (
                timezone.now() + timedelta(seconds=5)
            )

        scheduler.add_job(
            send_weekly_digest,
            trigger=CronTrigger(
                day_of_week='mon',
                hour=8,
                minute=0,
                timezone=settings.TIME_ZONE,
            ),
            id='weekly_digest',
            name='Еженедельная рассылка',
            max_instances=1,
            coalesce=True,
            misfire_grace_time=3600,
            replace_existing=True,
            **digest_options,
        )

        scheduler.add_job(
            delete_old_job_executions,
            trigger=CronTrigger(
                day_of_week='mon',
                hour=0,
                minute=0,
                timezone=settings.TIME_ZONE,
            ),
            id='delete_old_job_executions',
            name='Очистка истории выполнения задач',
            max_instances=1,
            replace_existing=True,
        )

        self.stdout.write(
            self.style.SUCCESS(
                'Планировщик News Portal запущен.'
            )
        )

        try:
            scheduler.start()

        except (KeyboardInterrupt, SystemExit):

            if scheduler.running:
                scheduler.shutdown()

            self.stdout.write(
                self.style.SUCCESS(
                    'Планировщик остановлен.'
                )
            )