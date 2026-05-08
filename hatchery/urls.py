# hatchery/urls.py
from django.urls import path
from . import views

app_name = 'hatchery'

urlpatterns = [
    # Batch URLs
    path('batches/', views.batch_list, name='batch_list'),
    path('batches/<uuid:batch_id>/', views.batch_detail, name='batch_detail'),
    path('batches/create/', views.batch_create, name='batch_create'),
    path('batches/<uuid:batch_id>/update/', views.batch_update, name='batch_update'),
    path('batches/<uuid:batch_id>/delete/', views.batch_delete, name='batch_delete'),

    # Pond URLs
    path('ponds/', views.pond_list, name='pond_list'),
    path('ponds/<int:pond_id>/', views.pond_detail, name='pond_detail'),

    # Water Quality URLs
    path('water-quality/', views.water_quality_list, name='water_quality_list'),
    path('water-quality/create/', views.water_quality_create, name='water_quality_create'),

    # Movement URLs
    path('movements/', views.movement_list, name='movement_list'),
    path('movements/create/', views.movement_create, name='movement_create'),

    # Feed URLs
    path('feed-logs/', views.feed_list, name='feed_list'),
    path('feed-logs/create/', views.feed_create, name='feed_create'),

    # Mortality URLs
    path('mortality/', views.mortality_list, name='mortality_list'),
    path('mortality/create/', views.mortality_create, name='mortality_create'),

    # Health URLs
    path('health/', views.health_list, name='health_list'),
    path('health/create/', views.health_create, name='health_create'),

    # Harvest URLs
    path('harvests/', views.harvest_list, name='harvest_list'),
    path('harvests/create/', views.harvest_create, name='harvest_create'),

    # Broodstock URLs
    path('broodstock/', views.broodstock_list, name='broodstock_list'),
    path('broodstock/create/', views.broodstock_create, name='broodstock_create'),
]