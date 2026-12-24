from django.apps import AppConfig


class AccountsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'accounts'

    def ready(self):
        from . import signals

        from allauth.socialaccount.providers.yandex.views import (
            YandexOAuth2Adapter
        )

        YandexOAuth2Adapter.authorize_url = (
            'https://oauth.yandex.ru/authorize'
        )
        YandexOAuth2Adapter.access_token_url = (
            'https://oauth.yandex.ru/token'
        )