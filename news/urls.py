from django.urls import path
from .views import NewsList, NewsDetail, NewsSearch


urlpatterns = [
    path('', NewsList.as_view(), name='news_list'),
    path('search/', NewsSearch.as_view(), name='news_search'),
    path('<int:pk>', NewsDetail.as_view(), name='news_detail'),
]