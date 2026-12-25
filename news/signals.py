from functools import partial

from django.db import transaction
from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import Post
from .tasks import send_new_post_notification_task


@receiver(post_save, sender=Post)
def notify_about_new_post(
        sender, instance, created, raw, using, **kwargs
):

    if created and not raw:

        transaction.on_commit(
            partial(
                send_new_post_notification_task.delay,
                instance.pk
            ),
            using=using,
            robust=True,
        )