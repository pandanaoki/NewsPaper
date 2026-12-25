from django.urls import path
from .views import NewsList, NewsDetail, NewsSearch
from .views import NewsCreate, NewsUpdate, NewsDelete

from .views import (
    CategoryList,
    subscribe_category,
    unsubscribe_category,
)

urlpatterns = [
    path('', NewsList.as_view(), name='news_list'),
    path('search/', NewsSearch.as_view(), name='news_search'),
    path('<int:pk>', NewsDetail.as_view(), name='news_detail'),
    path('create/', NewsCreate.as_view(), name='news_create'),
    path('<int:pk>/edit/', NewsUpdate.as_view(), name='news_update'),
    path('<int:pk>/delete/', NewsDelete.as_view(), name='news_delete'),
    path('categories/', CategoryList.as_view(), name='category_list'),

    path(
        'categories/<int:pk>/subscribe/',
        subscribe_category,
        name='subscribe_category'
    ),

    path(
        'categories/<int:pk>/unsubscribe/',
        unsubscribe_category,
        name='unsubscribe_category'
    ),
]