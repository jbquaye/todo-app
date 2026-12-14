from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('lists/<int:pk>/rename/', views.rename_list, name='rename_list'),
    path('lists/<int:pk>/delete/', views.delete_list, name='delete_list'),
]