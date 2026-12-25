from django.urls import path

from .views import (
    ArticleCreate,
    ArticleUpdate,
    ArticleDelete,
    ArticleDetail,
)


urlpatterns = [
    path(
        'create/',
        ArticleCreate.as_view(),
        name='article_create'
    ),
    path(
        '<int:pk>/edit/',
        ArticleUpdate.as_view(),
        name='article_update'
    ),
    path(
        '<int:pk>/delete/',
        ArticleDelete.as_view(),
        name='article_delete'
    ),
    path(
        '<int:pk>', 
         ArticleDetail.as_view(),
         name='article_detail'),
]