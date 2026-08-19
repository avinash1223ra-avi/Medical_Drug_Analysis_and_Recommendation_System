from functools import wraps
from django.shortcuts import redirect
from django.contrib import messages
from django.http import HttpResponseForbidden
from django.utils import timezone
from .models import Admin, AdminSession
import uuid


def admin_login_required(view_func):
    """
    Decorator to ensure admin is logged in.
    Redirects to admin login page if not authenticated.
    """
    @wraps(view_func)
    def _wrapped_view(request, *args, **kwargs):
        # Check if admin is logged in via session
        admin_id = request.session.get('admin_id')
        session_key = request.session.get('admin_session_key')
        
        if not admin_id or not session_key:
            messages.warning(request, 'Please log in as admin to access this page.')
            return redirect('admin_panel:login')
        
        try:
            # Verify admin session
            admin_session = AdminSession.objects.get(
                admin_id=admin_id,
                session_key=session_key
            )
            
            # Check if session is expired
            if admin_session.is_expired():
                admin_session.delete()
                request.session.flush()
                messages.warning(request, 'Your admin session has expired. Please log in again.')
                return redirect('admin_panel:login')
            
            # Update last activity
            admin_session.expires_at = timezone.now() + timezone.timedelta(hours=2)
            admin_session.save()
            
            # Add admin to request
            request.admin = admin_session.admin
            
        except AdminSession.DoesNotExist:
            request.session.flush()
            messages.warning(request, 'Invalid admin session. Please log in again.')
            return redirect('admin_panel:login')
        
        return view_func(request, *args, **kwargs)
    
    return _wrapped_view


def super_admin_required(view_func):
    """
    Decorator to ensure super admin access.
    Must be used after admin_login_required.
    """
    @wraps(view_func)
    def _wrapped_view(request, *args, **kwargs):
        if not hasattr(request, 'admin') or not request.admin.is_super_admin:
            messages.error(request, 'Access denied. Super admin privileges required.')
            return HttpResponseForbidden('Access denied. Super admin privileges required.')
        
        return view_func(request, *args, **kwargs)
    
    return _wrapped_view


def admin_logout(request):
    """
    Logout admin and clear session
    """
    admin_id = request.session.get('admin_id')
    session_key = request.session.get('admin_session_key')
    
    if admin_id and session_key:
        try:
            AdminSession.objects.filter(
                admin_id=admin_id,
                session_key=session_key
            ).delete()
        except AdminSession.DoesNotExist:
            pass
    
    request.session.flush()
    messages.success(request, 'You have been logged out successfully.')
    return redirect('admin_panel:login')


def create_admin_session(request, admin_user, remember_me=False):
    """
    Creates a new admin session and stores it in the database and browser.
    """
    session_key = str(uuid.uuid4())
    expires_at = timezone.now() + timezone.timedelta(hours=2) # Session expires in 2 hours
    if remember_me:
        expires_at = timezone.now() + timezone.timedelta(days=30) # "Remember me" for 30 days

    AdminSession.objects.filter(admin=admin_user, expires_at__lt=timezone.now()).delete()

    admin_session = AdminSession.objects.create(
        admin=admin_user,
        session_key=session_key,
        expires_at=expires_at,
        ip_address=request.META.get('REMOTE_ADDR'),
        user_agent=request.META.get('HTTP_USER_AGENT', '')
    )
    request.session['admin_id'] = admin_user.id
    request.session['admin_session_key'] = session_key
    request.session.set_expiry(int((expires_at - timezone.now()).total_seconds()))
    request.admin = admin_user
    return admin_session


def cleanup_expired_sessions():
    """
    Clean up expired admin sessions
    """
    expired_sessions = AdminSession.objects.filter(
        expires_at__lt=timezone.now()
    )
    count = expired_sessions.count()
    expired_sessions.delete()
    return count
