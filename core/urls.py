# core/urls.py
from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('users/', views.user_list, name='user_list'),
    path('users/create/', views.user_create, name='user_create'),
    path('users/<int:user_id>/edit/', views.user_update, name='user_update'),
    path('users/<int:user_id>/delete/', views.user_delete, name='user_delete'),
    path('profile/', views.profile, name='profile'),  # Add this line

    path('species/', views.species_list, name='species_list'),
    path('species/create/', views.species_create, name='species_create'),
    path('species/<int:species_id>/update/', views.species_update, name='species_update'),
    path('species/<int:species_id>/delete/', views.species_delete, name='species_delete'),
]