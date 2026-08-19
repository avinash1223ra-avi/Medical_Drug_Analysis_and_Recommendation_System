from django.urls import path
from . import admin_views

app_name = 'admin_panel'

urlpatterns = [
    # Admin Authentication
    path('login/', admin_views.admin_login, name='login'),
    path('logout/', admin_views.admin_logout_view, name='logout'),
    
    # Admin Dashboard
    path('dashboard/', admin_views.admin_dashboard, name='dashboard'),
    
    # Admin Management
    path('drugs/', admin_views.admin_drugs, name='drugs'),
    path('categories/', admin_views.admin_categories, name='categories'),
    path('analyses/', admin_views.admin_analyses, name='analyses'),
    
    # Admin Profile
    path('profile/', admin_views.admin_profile, name='profile'),
    path('change-password/', admin_views.admin_change_password, name='change_password'),
    
    # Super Admin Only
    path('admin-users/', admin_views.admin_users, name='admin_users'),
    path('create-admin/', admin_views.create_admin_user, name='create_admin'),
    
    # Settings
    path('settings/', admin_views.admin_settings, name='settings'),
]
