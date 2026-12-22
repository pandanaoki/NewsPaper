from django.views.generic import ListView, DetailView
from .models import Post, type_news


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