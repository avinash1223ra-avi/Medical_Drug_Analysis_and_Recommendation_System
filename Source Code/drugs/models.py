"""
Drug Analyzer System - Drug Models Module

This module defines the core data models for the Drug Analyzer application,
including drug categories, drugs, analysis records, images, and administrative
user management.

Models:
    - DrugCategory: Categories for organizing drugs (e.g., antibiotics, painkillers)
    - Drug: Main drug information with details about composition, usage, and safety
    - DrugAnalysis: Laboratory analysis results and quality control data
    - DrugImage: Image attachments for drug documentation
    - Admin: Separate admin authentication system
    - AdminSession: Session management for admin users

Author: [Your Name]
Date: 2024
License: Educational Purpose
"""
from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator
from django.contrib.auth.hashers import make_password, check_password
from django.core.exceptions import ValidationError
import os
from django.conf import settings


class DrugCategory(models.Model):
    """
    Model representing a category for organizing different types of drugs.
    
    Categories help classify drugs into groups such as:
    - Antibiotics
    - Painkillers
    - Cardiovascular drugs
    - Vitamins and supplements
    
    Attributes:
        name (CharField): Unique category name (e.g., "Antibiotics")
        description (TextField): Detailed description of what this category includes
        created_at (DateTimeField): Automatic timestamp for when category was created
    """
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name_plural = "Drug Categories"
        ordering = ['name']
    
    def __str__(self):
        return self.name


class Drug(models.Model):
    """Main drug model for storing drug information"""
    name = models.CharField(max_length=200)
    generic_name = models.CharField(max_length=200, blank=True)
    category = models.ForeignKey(DrugCategory, on_delete=models.CASCADE, related_name='drugs')
    description = models.TextField()
    dosage_form = models.CharField(max_length=100, blank=True)  # tablet, capsule, injection, etc.
    strength = models.CharField(max_length=50, blank=True)  # 500mg, 10ml, etc.
    manufacturer = models.CharField(max_length=200, blank=True)
    indication = models.TextField(help_text="What the drug is used for")
    contraindications = models.TextField(blank=True, help_text="When not to use this drug")
    side_effects = models.TextField(blank=True)
    interactions = models.TextField(blank=True, help_text="Drug interactions")
    storage_conditions = models.TextField(blank=True)
    price = models.DecimalField(max_digits=8, decimal_places=2, default=299.00)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['name']
        unique_together = ['name', 'manufacturer']
    
    def __str__(self):
        return f"{self.name} ({self.strength})"


class DrugAnalysis(models.Model):
    """Model for storing drug analysis results"""
    ANALYSIS_TYPES = [
        ('composition', 'Composition Analysis'),
        ('purity', 'Purity Test'),
        ('potency', 'Potency Test'),
        ('contamination', 'Contamination Test'),
        ('stability', 'Stability Test'),
    ]
    
    drug = models.ForeignKey(Drug, on_delete=models.CASCADE, related_name='analyses')
    analysis_type = models.CharField(max_length=20, choices=ANALYSIS_TYPES)
    performed_by = models.ForeignKey(User, on_delete=models.CASCADE)
    analysis_date = models.DateTimeField(auto_now_add=True)
    results = models.TextField()
    methodology = models.TextField(blank=True)
    equipment_used = models.CharField(max_length=200, blank=True)
    conclusion = models.TextField()
    is_passed = models.BooleanField(default=True)
    notes = models.TextField(blank=True)
    
    class Meta:
        ordering = ['-analysis_date']
        verbose_name_plural = "Drug Analyses"
    
    def __str__(self):
        return f"{self.drug.name} - {self.get_analysis_type_display()}"


class DrugImage(models.Model):
    """Model for storing drug images"""
    drug = models.ForeignKey(Drug, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='drug_images/')
    caption = models.CharField(max_length=200, blank=True)
    uploaded_by = models.ForeignKey(User, on_delete=models.CASCADE)
    uploaded_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.drug.name} - Image {self.id}"


class Admin(models.Model):
    """Separate admin model for admin authentication system"""
    username = models.CharField(max_length=150, unique=True)
    email = models.EmailField(unique=True)
    password_hash = models.CharField(max_length=255)
    first_name = models.CharField(max_length=150, blank=True)
    last_name = models.CharField(max_length=150, blank=True)
    is_active = models.BooleanField(default=True)
    is_super_admin = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    last_login = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        db_table = 'admin_users'
        verbose_name = 'Admin User'
        verbose_name_plural = 'Admin Users'
    
    def __str__(self):
        return f"{self.username} ({self.email})"
    
    def set_password(self, raw_password):
        """Set password hash"""
        self.password_hash = make_password(raw_password)
    
    def check_password(self, raw_password):
        """Check password"""
        return check_password(raw_password, self.password_hash)
    
    def get_full_name(self):
        """Get full name"""
        return f"{self.first_name} {self.last_name}".strip()
    
    @classmethod
    def authenticate(cls, username=None, email=None, password=None):
        """Authenticate admin user"""
        try:
            if username:
                admin = cls.objects.get(username=username, is_active=True)
            elif email:
                admin = cls.objects.get(email=email, is_active=True)
            else:
                return None
            
            if admin.check_password(password):
                return admin
            return None
        except cls.DoesNotExist:
            return None
    
    @classmethod
    def create_super_admin(cls, username, email, password, first_name="Super", last_name="Admin"):
        """Create super admin user"""
        admin = cls(
            username=username,
            email=email,
            first_name=first_name,
            last_name=last_name,
            is_super_admin=True,
            is_active=True
        )
        admin.set_password(password)
        admin.save()
        return admin


class AdminSession(models.Model):
    """Admin session management"""
    admin = models.ForeignKey(Admin, on_delete=models.CASCADE)
    session_key = models.CharField(max_length=40, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField()
    ip_address = models.GenericIPAddressField()
    user_agent = models.TextField(blank=True)
    
    class Meta:
        db_table = 'admin_sessions'
        verbose_name = 'Admin Session'
        verbose_name_plural = 'Admin Sessions'
    
    def __str__(self):
        return f"{self.admin.username} - {self.session_key[:8]}..."
    
    def is_expired(self):
        """Check if session is expired"""
        from django.utils import timezone
        return timezone.now() > self.expires_at



class Prescription(models.Model):
    """Model for storing uploaded prescriptions and medicine recommendations"""
    STATUS_CHOICES = [
        ('pending', 'Pending Review'),
        ('processing', 'Processing'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]
    
    # User information
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='prescriptions', null=True, blank=True)
    patient_name = models.CharField(max_length=200)
    patient_email = models.EmailField()
    patient_phone = models.CharField(max_length=20)
    patient_age = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(150)])
    patient_gender = models.CharField(max_length=10, choices=[('male', 'Male'), ('female', 'Female'), ('other', 'Other')])
    
    # Prescription details
    prescription_image = models.ImageField(upload_to='prescriptions/')
    doctor_name = models.CharField(max_length=200, blank=True)
    hospital_name = models.CharField(max_length=200, blank=True)
    prescription_date = models.DateField(null=True, blank=True)
    
    # Extracted information
    extracted_medicines = models.TextField(blank=True, help_text="Medicines extracted from prescription")
    medical_conditions = models.TextField(blank=True, help_text="Medical conditions mentioned")
    special_instructions = models.TextField(blank=True)
    
    # Recommendations
    recommended_drugs = models.ManyToManyField(Drug, related_name='prescription_recommendations', blank=True)
    pharmacist_notes = models.TextField(blank=True)
    
    # Status and tracking
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    uploaded_at = models.DateTimeField(auto_now_add=True)
    processed_at = models.DateTimeField(null=True, blank=True)
    processed_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='processed_prescriptions')
    
    # Delivery information
    delivery_address = models.TextField(blank=True)
    delivery_pincode = models.CharField(max_length=10, blank=True)
    delivery_city = models.CharField(max_length=100, blank=True)
    delivery_state = models.CharField(max_length=100, blank=True)
    
    class Meta:
        ordering = ['-uploaded_at']
        verbose_name = 'Prescription'
        verbose_name_plural = 'Prescriptions'
    
    def __str__(self):
        return f"Prescription #{self.id} - {self.patient_name} ({self.status})"
    
    def get_status_badge_class(self):
        """Return Bootstrap badge class based on status"""
        status_classes = {
            'pending': 'warning',
            'processing': 'info',
            'completed': 'success',
            'cancelled': 'danger',
        }
        return status_classes.get(self.status, 'secondary')
