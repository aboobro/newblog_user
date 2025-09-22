from django.urls import path

from .views import (
    ArticleListView,
    ArticleUpdateView,
    ArticleDeleteView,
    ArticleDetailView,
    ArticleCreateView ,
    LikeView ,
)
urlpatterns = [
    path('new/' , ArticleCreateView.as_view(), name='article_new'),
    path('<int:pk>/update', ArticleUpdateView.as_view(), name="article_update"),
    path('<int:pk>/', ArticleDetailView.as_view(), name='article_detail'),
    path('like/<int:pk>/', LikeView , name='article_like'),
    path('<int:pk>/delete', ArticleDeleteView.as_view(), name='article_delete'),
    path('', ArticleListView.as_view(), name='article_list'),
]