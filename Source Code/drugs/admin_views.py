from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.models import User
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from django.views.generic import TemplateView
from django.db.models import Count, Q
from django.utils import timezone
from datetime import datetime, timedelta
import json

from .models import Drug, DrugCategory, DrugAnalysis, DrugImage, Admin
from .forms import AdminLoginForm, AdminProfileForm, AdminPasswordChangeForm
from .admin_decorators import admin_login_required, super_admin_required, create_admin_session, admin_logout


def admin_login(request):
    """
    Admin login view - separate from user login
    """
    if request.method == 'POST':
        form = AdminLoginForm(request.POST)
        if form.is_valid():
            admin = form.cleaned_data['admin']
            
            # Create admin session
            remember_me = form.cleaned_data.get('remember_me', False)
            create_admin_session(request, admin, remember_me)
            
            messages.success(request, f'Welcome back, {admin.get_full_name() or admin.username}!')
            
            # Redirect to admin dashboard
            next_url = request.GET.get('next', 'admin_panel:dashboard')
            return redirect(next_url)
    else:
        form = AdminLoginForm()
    
    context = {
        'form': form,
        'title': 'Admin Login',
        'page_title': 'Admin Login - MediCare Pharmacy'
    }
    return render(request, 'admin/login.html', context)


@admin_login_required
def admin_dashboard(request):
    """
    Admin dashboard - main admin panel
    """
    # Get statistics
    total_drugs = Drug.objects.count()
    total_categories = DrugCategory.objects.count()
    total_analyses = DrugAnalysis.objects.count()
    
    # Recent activities
    recent_drugs = Drug.objects.order_by('-created_at')[:5]
    recent_analyses = DrugAnalysis.objects.order_by('-analysis_date')[:5]
    
    # Monthly statistics
    current_month = timezone.now().replace(day=1)
    monthly_drugs = Drug.objects.filter(created_at__gte=current_month).count()
    monthly_analyses = DrugAnalysis.objects.filter(analysis_date__gte=current_month).count()
    
    # Category distribution
    category_stats = DrugCategory.objects.annotate(
        drug_count=Count('drugs')
    ).order_by('-drug_count')[:10]
    
    context = {
        'title': 'Admin Dashboard',
        'page_title': 'Admin Dashboard - MediCare Pharmacy',
        'admin': request.admin,
        'stats': {
            'total_drugs': total_drugs,
            'total_categories': total_categories,
            'total_analyses': total_analyses,
            'monthly_drugs': monthly_drugs,
            'monthly_analyses': monthly_analyses,
        },
        'recent_drugs': recent_drugs,
        'recent_analyses': recent_analyses,
        'category_stats': category_stats,
    }
    return render(request, 'admin/dashboard.html', context)


@admin_login_required
def admin_drugs(request):
    """
    Admin drugs management
    """
    search_query = request.GET.get('search', '')
    category_filter = request.GET.get('category', '')
    
    drugs = Drug.objects.all()
    
    if search_query:
        drugs = drugs.filter(
            Q(name__icontains=search_query) |
            Q(generic_name__icontains=search_query) |
            Q(manufacturer__icontains=search_query)
        )
    
    if category_filter:
        drugs = drugs.filter(category_id=category_filter)
    
    drugs = drugs.order_by('-id')
    categories = DrugCategory.objects.all()
    
    context = {
        'title': 'Manage Drugs',
        'page_title': 'Drug Management - Admin Panel',
        'admin': request.admin,
        'drugs': drugs,
        'categories': categories,
        'search_query': search_query,
        'category_filter': category_filter,
    }
    return render(request, 'admin/drugs.html', context)


@admin_login_required
def admin_categories(request):
    """
    Admin categories management
    """
    categories = DrugCategory.objects.annotate(
        drug_count=Count('drugs')
    ).order_by('-id')
    
    context = {
        'title': 'Manage Categories',
        'page_title': 'Category Management - Admin Panel',
        'admin': request.admin,
        'categories': categories,
    }
    return render(request, 'admin/categories.html', context)


@admin_login_required
def admin_analyses(request):
    """
    Admin analyses management
    """
    search_query = request.GET.get('search', '')
    
    analyses = DrugAnalysis.objects.select_related('drug').all()
    
    if search_query:
        analyses = analyses.filter(
            Q(drug__name__icontains=search_query) |
            Q(analysis_type__icontains=search_query)
        )
    
    analyses = analyses.order_by('-id')
    
    context = {
        'title': 'Manage Analyses',
        'page_title': 'Analysis Management - Admin Panel',
        'admin': request.admin,
        'analyses': analyses,
        'search_query': search_query,
    }
    return render(request, 'admin/analyses.html', context)


@admin_login_required
def admin_profile(request):
    """
    Admin profile management
    """
    if request.method == 'POST':
        form = AdminProfileForm(request.POST, instance=request.admin)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('admin_panel:profile')
    else:
        form = AdminProfileForm(instance=request.admin)
    
    context = {
        'title': 'Admin Profile',
        'page_title': 'Admin Profile - MediCare Pharmacy',
        'admin': request.admin,
        'form': form,
    }
    return render(request, 'admin/profile.html', context)


@admin_login_required
def admin_change_password(request):
    """
    Admin password change
    """
    if request.method == 'POST':
        form = AdminPasswordChangeForm(request.admin, request.POST)
        if form.is_valid():
            new_password = form.cleaned_data['new_password']
            request.admin.set_password(new_password)
            request.admin.save()
            messages.success(request, 'Password changed successfully!')
            return redirect('admin_panel:profile')
    else:
        form = AdminPasswordChangeForm(request.admin)
    
    context = {
        'title': 'Change Password',
        'page_title': 'Change Password - Admin Panel',
        'admin': request.admin,
        'form': form,
    }
    return render(request, 'admin/change_password.html', context)


@super_admin_required
@admin_login_required
def admin_users(request):
    """
    Admin users management (super admin only)
    """
    admins = Admin.objects.all().order_by('-created_at')
    
    context = {
        'title': 'Manage Admin Users',
        'page_title': 'Admin Users - Super Admin Panel',
        'admin': request.admin,
        'admins': admins,
    }
    return render(request, 'admin/admin_users.html', context)


@super_admin_required
@admin_login_required
def create_admin_user(request):
    """
    Create new admin user (super admin only)
    """
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        first_name = request.POST.get('first_name', '')
        last_name = request.POST.get('last_name', '')
        is_super_admin = request.POST.get('is_super_admin') == 'on'
        
        if username and email and password:
            try:
                admin = Admin.objects.create(
                    username=username,
                    email=email,
                    first_name=first_name,
                    last_name=last_name,
                    is_super_admin=is_super_admin
                )
                admin.set_password(password)
                admin.save()
                messages.success(request, f'Admin user "{username}" created successfully!')
                return redirect('admin_panel:admin_users')
            except Exception as e:
                messages.error(request, f'Error creating admin user: {str(e)}')
        else:
            messages.error(request, 'Please fill in all required fields.')
    
    context = {
        'title': 'Create Admin User',
        'page_title': 'Create Admin User - Super Admin Panel',
        'admin': request.admin,
    }
    return render(request, 'admin/create_admin.html', context)


def admin_logout_view(request):
    """
    Admin logout view
    """
    return admin_logout(request)


@admin_login_required
def admin_settings(request):
    """
    Admin settings page
    """
    # Get statistics for settings page
    total_drugs = Drug.objects.count()
    total_categories = DrugCategory.objects.count()
    total_analyses = DrugAnalysis.objects.count()
    total_admins = Admin.objects.count()
    
    context = {
        'title': 'Admin Settings',
        'page_title': 'Admin Settings - MediCare Pharmacy',
        'admin': request.admin,
        'stats': {
            'total_drugs': total_drugs,
            'total_categories': total_categories,
            'total_analyses': total_analyses,
            'total_admins': total_admins,
        }
    }
    return render(request, 'admin/settings.html', context)
