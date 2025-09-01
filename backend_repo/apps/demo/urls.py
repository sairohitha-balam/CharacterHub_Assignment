from django.urls import path
from .views import PostListWithCommentsView

urlpatterns = [
    path('posts/', PostListWithCommentsView.as_view(), name='post-list-with-comments'),
]
