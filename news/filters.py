from django import forms
from django.db.models import Q
from django_filters import FilterSet, CharFilter, DateFilter

from .models import Post


class PostFilter(FilterSet):
    title = CharFilter(
        field_name='title',
        lookup_expr='icontains',
        label='Название новости',
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Введите название новости',
        }),
    )

    author = CharFilter(
        method='filter_author',
        label='Имя автора',
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Введите имя автора',
        }),
    )

    date_after = DateFilter(
        field_name='time_posted',
        lookup_expr='date__gt',
        label='Опубликовано позже',
        widget=forms.DateInput(attrs={
            'class': 'form-control',
            'type': 'date',
        }, format='%Y-%m-%d'),
    )

    def filter_author(self, queryset, name, value):
        return queryset.filter(
            Q(author__user__username__icontains=value)
            | Q(author__user__first_name__icontains=value)
            | Q(author__user__last_name__icontains=value)
        )

    class Meta:
        model = Post
        fields = ['title', 'author', 'date_after']