# compliance/urls.py
from django.urls import path
from . import views

app_name = 'compliance'

urlpatterns = [
    path('', views.index, name='index'),
    path('certificates/', views.certificate_list, name='certificate_list'),
    path('certificates/generate/<uuid:batch_id>/', views.generate_export_certificate, name='generate_certificate'),
    path('audit-logs/', views.audit_logs, name='audit_logs'),
]