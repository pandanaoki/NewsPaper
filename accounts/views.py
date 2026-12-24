from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.models import User
from django.urls import reverse_lazy
from django.views.generic import TemplateView, UpdateView

from .forms import ProfileForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import Group
from django.shortcuts import redirect
from django.views.decorators.http import require_POST
from django.db import transaction

from news.models import Author

class ProfileView(LoginRequiredMixin, TemplateView):
    template_name = 'accounts/profile.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['is_author'] = self.request.user.groups.filter(
            name='authors'
        ).exists()

        return context


class ProfileUpdate(LoginRequiredMixin, UpdateView):
    model = User
    form_class = ProfileForm
    template_name = 'accounts/profile_edit.html'
    success_url = reverse_lazy('profile')

    def get_object(self, queryset=None):
        return self.request.user

@login_required
@require_POST
@transaction.atomic
def become_author(request):
    authors_group = Group.objects.get(name='authors')

    Author.objects.get_or_create(user=request.user)

    request.user.groups.add(authors_group)

    return redirect('/accounts/profile/')

