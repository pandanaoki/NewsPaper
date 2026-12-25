from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
)
from django.urls import reverse_lazy

from .models import Post, Category, Author, type_news, type_arti
from .forms import PostForm
from .filters import PostFilter

from django.contrib.auth.mixins import (
    LoginRequiredMixin,
    PermissionRequiredMixin,
)

from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect
from django.views.decorators.http import require_POST
from django.db import transaction

from django.utils import timezone


class NewsList(ListView):
    model = Post
    ordering = '-time_posted'
    template_name = 'news.html'
    context_object_name = 'news'
    paginate_by = 10

    def get_queryset(self):
        return super().get_queryset().filter(type_of_post=type_news)


class NewsDetail(DetailView):
    model = Post
    template_name = 'post.html'
    context_object_name = 'post'

    def get_queryset(self):
        return super().get_queryset().filter(type_of_post=type_news)

class NewsSearch(NewsList):
    template_name = 'news_search.html'

    def get_queryset(self):
        queryset = super().get_queryset()

        self.filterset = PostFilter(
            self.request.GET,
            queryset=queryset
        )

        return self.filterset.qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['filterset'] = self.filterset
        return context

class NewsCreate(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    permission_required = 'news.add_post'
    model = Post
    form_class = PostForm
    template_name = 'post_edit.html'
    success_url = reverse_lazy('news_list')

    extra_context = {
        'page_title': 'Создание новости',
    }

    @transaction.atomic
    def form_valid(self, form):
        author, _ = Author.objects.get_or_create(
            user=self.request.user
        )

        today = timezone.localdate()

        news_count = Post.objects.filter(
            author=author,
            type_of_post=type_news,
            time_posted__date=today,
        ).count()

        if news_count >= 3:
            form.add_error(
                None,
                'Вы уже опубликовали три новости сегодня. '
                'Попробуйте завтра.'
            )

            return self.form_invalid(form)

        post = form.save(commit=False)
        post.author = author
        post.type_of_post = type_news

        return super().form_valid(form)


class ArticleCreate(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    permission_required = 'news.add_post'
    model = Post
    form_class = PostForm
    template_name = 'post_edit.html'
    success_url = reverse_lazy('news_list')

    extra_context = {
        'page_title': 'Создание статьи',
    }

    @transaction.atomic
    def form_valid(self, form):
        author, _ = Author.objects.get_or_create(
            user=self.request.user
        )

        today = timezone.localdate()

        article_count = Post.objects.filter(
            author=author,
            type_of_post=type_arti,
            time_posted__date=today,
        ).count()

        if article_count >= 3:
            form.add_error(
                None,
                'Вы уже опубликовали три статьи сегодня. '
                'Попробуйте завтра.'
            )

            return self.form_invalid(form)

        post = form.save(commit=False)
        post.author = author
        post.type_of_post = type_arti

        return super().form_valid(form)

class NewsUpdate(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'news.change_post'
    model = Post
    form_class = PostForm
    template_name = 'post_edit.html'
    success_url = reverse_lazy('news_list')

    extra_context = {
        'page_title': 'Редактирование новости',
    }

    def get_queryset(self):
        return super().get_queryset().filter(
            type_of_post=type_news
        )


class ArticleUpdate(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'news.change_post'
    model = Post
    form_class = PostForm
    template_name = 'post_edit.html'
    success_url = reverse_lazy('news_list')

    extra_context = {
        'page_title': 'Редактирование статьи',
    }

    def get_queryset(self):
        return super().get_queryset().filter(
            type_of_post=type_arti
        )

class NewsDelete(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    permission_required = 'news.delete_post'
    model = Post
    template_name = 'post_delete.html'
    success_url = reverse_lazy('news_list')
    context_object_name = 'post'

    extra_context = {
        'page_title': 'Удаление новости',
    }

    def get_queryset(self):
        return super().get_queryset().filter(
            type_of_post=type_news
        )


class ArticleDelete(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    permission_required = 'news.delete_post'
    model = Post
    template_name = 'post_delete.html'
    success_url = reverse_lazy('news_list')
    context_object_name = 'post'

    extra_context = {
        'page_title': 'Удаление статьи',
    }

    def get_queryset(self):
        return super().get_queryset().filter(
            type_of_post=type_arti
        )

class CategoryList(ListView):
    model = Category
    template_name = 'categories.html'
    context_object_name = 'categories'
    ordering = 'name'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        if self.request.user.is_authenticated:
            context['subscribed_category_ids'] = set(
                self.request.user.subscribed_categories.values_list(
                    'pk', flat=True
                )
            )
        else:
            context['subscribed_category_ids'] = set()

        return context

@login_required
@require_POST
def subscribe_category(request, pk):
    category = get_object_or_404(Category, pk=pk)
    category.subscribers.add(request.user)

    return redirect('category_list')

@login_required
@require_POST
def unsubscribe_category(request, pk):
    category = get_object_or_404(Category, pk=pk)
    category.subscribers.remove(request.user)

    return redirect('category_list')

class ArticleDetail(DetailView):
    model = Post
    template_name = 'post.html'
    context_object_name = 'post'

    def get_queryset(self):
        return super().get_queryset().filter(
            type_of_post=type_arti
        )