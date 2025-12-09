from django.urls import path
from . import views

urlpatterns = [
    path('', views.homepage, name='homepage'),
    path('post/<slug>/', views.post, name='post'),
    path('about/', views.about, name='about'),
    path('search/', views.search, name='search'),
    path('postlist/<slug>/', views.postlist, name='postlist'),
    path('posts/', views.allposts, name='allposts'),
    path('tags/', views.tags_list, name='tags_list'),  # ✅ burada əlavə etdik
]  