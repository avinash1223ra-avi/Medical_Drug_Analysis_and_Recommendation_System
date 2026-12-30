from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

app_name = 'drugs'

urlpatterns = [
    path('', views.drug_list, name='drug_list'),
    path('category/<int:category_id>/', views.drugs_by_category, name='drugs_by_category'),
    path('drug/<int:drug_id>/', views.drug_detail, name='drug_detail'),
    path('search/', views.drug_search, name='drug_search'),
    path('analysis-system/', views.drug_analysis_system, name='drug_analysis_system'),
    path('add/', views.add_drug, name='add_drug'),
    path('edit/<int:drug_id>/', views.edit_drug, name='edit_drug'),
    path('delete/<int:drug_id>/', views.delete_drug, name='delete_drug'),
    path('analysis/<int:drug_id>/', views.add_analysis, name='add_analysis'),
    path('analysis/view/<int:analysis_id>/', views.view_analysis, name='view_analysis'),
    path('signup/', views.signup_view, name='signup'),
    path('consult-doctor/', views.consult_doctor, name='consult_doctor'),
    path('lab-tests/', views.lab_tests, name='lab_tests'),
    path('health-tips/', views.health_tips, name='health_tips'),
    path('submit-health-question/', views.submit_health_question, name='submit_health_question'),
    path('help/', views.help_center, name='help'),
    path('contact/', views.contact_us, name='contact'),
    # ML Symptom Checker
    path('ml/', views.ml_dashboard, name='ml_dashboard'),
    path('symptom-checker/', views.symptom_checker, name='symptom_checker'),
    # Prescription URLs
    path('upload-prescription/', views.upload_prescription, name='upload_prescription'),
    path('prescription/<int:prescription_id>/recommendations/', views.prescription_recommendations, name='prescription_recommendations'),
    path('my-prescriptions/', views.my_prescriptions, name='my_prescriptions'),
    path('prescription/<int:prescription_id>/', views.prescription_detail, name='prescription_detail'),
    # Authentication URLs
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    # Payment URLs
    path('buy/<int:drug_id>/', views.create_order, name='create_order'),
    path('payment-success/', views.payment_success, name='payment_success'),
    path('cart/', views.cart_view, name='cart'),
    path('cart/create-order/', views.cart_create_order, name='cart_create_order'),
]
