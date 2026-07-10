from django.urls import path
from . import views

app_name = 'blog'

urlpatterns = [
    path('', views.BlogListView.as_view(), name='post_list'),
    path('<int:pk>/', views.BlogDetailView.as_view(), name='post_detail'),
    path('create/', views.BlogCreateView.as_view(), name='post_create'),
    path('<int:pk>/update/', views.BlogUpdateView.as_view(), name='post_update'),
    path('<int:pk>/delete/', views.BlogDeleteView.as_view(), name='post_delete'),
]