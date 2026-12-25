from datetime import timedelta

from django.utils import timezone
from django_apscheduler import util

from allauth.account.models import EmailAddress

from .models import Post
from .notifications import get_post_url, send_template_email
from django_apscheduler.models import DjangoJobExecution

@util.close_old_connections
def send_weekly_digest():
    end_date = timezone.now()
    start_date = end_date - timedelta(days=7)

    recipients = EmailAddress.objects.filter(
        user__subscribed_categories__isnull=False,
        user__is_active=True,
        verified=True,
        primary=True,
    ).select_related('user').distinct()

    sent_count = 0

    for recipient in recipients:

        posts = Post.objects.filter(
            category__subscribers=recipient.user,
            time_posted__gte=start_date,
            time_posted__lt=end_date,
        ).distinct().order_by('-time_posted', '-pk')

        publications = [
            {
                'post': post,
                'url': get_post_url(post),
            }
            for post in posts
        ]

        if not publications:
            continue

        context = {
            'username': recipient.user.username,
            'publications': publications,
            'start_date': start_date,
            'end_date': end_date,
        }

        sent_count += send_template_email(
            subject='News Portal — еженедельный обзор',
            template_name='emails/weekly_digest',
            context=context,
            recipient_email=recipient.email,
        )

    print(f'Еженедельная рассылка завершена. Писем: {sent_count}')

@util.close_old_connections
def delete_old_job_executions(max_age=604800):
    DjangoJobExecution.objects.delete_old_job_executions(
        max_age
    )