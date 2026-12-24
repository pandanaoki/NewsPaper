from django.urls import path

from .views import ProfileView, ProfileUpdate
from .views import become_author

urlpatterns = [
    path('profile/', ProfileView.as_view(), name='profile'),
    path('profile/edit/', ProfileUpdate.as_view(), name='profile_edit'),
    path('become-author/', become_author, name='become_author'),
]