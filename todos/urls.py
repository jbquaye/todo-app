from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('lists/<int:pk>/', views.list_detail, name='list_detail'),
    path('lists/<int:pk>/rename/', views.rename_list, name='rename_list'),
    path('lists/<int:pk>/delete/', views.delete_list, name='delete_list'),
    path('items/<int:pk>/edit/', views.edit_item, name='edit_item'),
    path('items/<int:pk>/toggle/', views.toggle_item, name='toggle_item'),
    path('items/<int:pk>/delete/', views.delete_item, name='delete_item'),
]