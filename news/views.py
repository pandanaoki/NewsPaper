from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
)
from django.urls import reverse_lazy

from .models import Post, type_news, type_arti
from .forms import PostForm
from .filters import PostFilter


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

class NewsCreate(CreateView):
    model = Post
    form_class = PostForm
    template_name = 'post_edit.html'
    success_url = reverse_lazy('news_list')

    extra_context = {
        'page_title': 'Создание новости',
    }

    def form_valid(self, form):
        post = form.save(commit=False)
        post.type_of_post = type_news
        return super().form_valid(form)


class ArticleCreate(CreateView):
    model = Post
    form_class = PostForm
    template_name = 'post_edit.html'
    success_url = reverse_lazy('news_list')

    extra_context = {
        'page_title': 'Создание статьи',
    }

    def form_valid(self, form):
        post = form.save(commit=False)
        post.type_of_post = type_arti
        return super().form_valid(form)

class NewsUpdate(UpdateView):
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


class ArticleUpdate(UpdateView):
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

class NewsDelete(DeleteView):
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


class ArticleDelete(DeleteView):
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