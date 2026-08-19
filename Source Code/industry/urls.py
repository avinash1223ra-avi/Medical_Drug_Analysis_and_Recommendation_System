from django.urls import path
from . import views

app_name = 'industry'

urlpatterns = [
    path('', views.industry_dashboard, name='dashboard'),
    path('profile/', views.industry_profile, name='profile'),
    path('profile/edit/', views.edit_profile, name='edit_profile'),
    path('quality-control/', views.quality_control_list, name='quality_control_list'),
    path('quality-control/add/', views.add_quality_control, name='add_quality_control'),
    path('quality-control/<int:qc_id>/', views.quality_control_detail, name='quality_control_detail'),
    path('manufacturing/', views.manufacturing_records, name='manufacturing_records'),
    path('manufacturing/add/', views.add_manufacturing_record, name='add_manufacturing_record'),
    path('compliance/', views.compliance_records, name='compliance_records'),
    path('compliance/add/', views.add_compliance_record, name='add_compliance_record'),
    path('reports/', views.industry_reports, name='reports'),
    path('reports/generate/', views.generate_report, name='generate_report'),
]
