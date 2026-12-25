from django.conf import settings
from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string
from django.urls import reverse

from allauth.account.models import EmailAddress

from .models import Post, type_news

def get_post_url(post):
    if post.type_of_post == type_news:
        url_name = 'news_detail'
    else:
        url_name = 'article_detail'

    return settings.SITE_URL.rstrip('/') + reverse(
        url_name,
        kwargs={'pk': post.pk}
    )


def send_template_email(subject, template_name, context, recipient_email):
    text_content = render_to_string(
        f'{template_name}.txt',
        context
    )

    html_content = render_to_string(
        f'{template_name}.html',
        context
    )

    message = EmailMultiAlternatives(
        subject=subject,
        body=text_content,
        from_email=settings.DEFAULT_FROM_EMAIL,
        to=[recipient_email],
    )

    message.attach_alternative(html_content, 'text/html')
    return message.send()


def send_new_post_notification(post_id):
    post = Post.objects.filter(pk=post_id).first()

    if post is None:
        return

    categories = post.category.all()

    recipients = EmailAddress.objects.filter(
        user__subscribed_categories__in=categories,
        user__is_active=True,
        verified=True,
        primary=True,
    ).select_related('user').distinct()

    category_names = ', '.join(
        category.name for category in categories
    )

    for recipient in recipients:
        context = {
            'username': recipient.user.username,
            'post': post,
            'categories': category_names,
            'post_url': get_post_url(post),
        }

        send_template_email(
            subject='News Portal — новая публикация',
            template_name='emails/new_post',
            context=context,
            recipient_email=recipient.email,
        )
