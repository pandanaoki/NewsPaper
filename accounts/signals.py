from django.contrib.auth.models import Group
from django.dispatch import receiver
from allauth.account.signals import user_signed_up, user_logged_in


@receiver(user_signed_up)
@receiver(user_logged_in)
def add_user_to_common_group(sender, request, user, **kwargs):
    common_group, _ = Group.objects.get_or_create(name='common')
    user.groups.add(common_group)