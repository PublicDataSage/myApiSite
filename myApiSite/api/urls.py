from django.urls import path
from . import views

urlpatterns = [
    path('', views.blogpost_app, name='blogpost-app'),
    path('api/blogposts/', views.BlogPostListCreate.as_view(), name='blog-view-create'),
    path('api/blogposts/<int:pk>/', views.BlogPostRetrieveUpdateDestroy.as_view(), name='blog-detail'),
]
