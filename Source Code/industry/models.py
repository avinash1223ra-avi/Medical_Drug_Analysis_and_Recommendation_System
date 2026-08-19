"""
Drug Analyzer System - Industry Models Module

This module defines data models for pharmaceutical industry operations:
    - IndustryProfile: Extended profile for industry professionals
    - QualityControl: Quality assurance and testing records
    - ManufacturingRecord: Production and batch records
    - RegulatoryCompliance: Compliance tracking for FDA, EMA, WHO
    - IndustryReport: Automated reporting and analytics

These models support quality control workflows, manufacturing documentation,
regulatory compliance, and industry-specific reporting.

Author: [Your Name]
Date: 2024
License: Educational Purpose
"""
from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator


class IndustryProfile(models.Model):
    """Extended profile for industry staff"""
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    employee_id = models.CharField(max_length=20, unique=True)
    department = models.CharField(max_length=100)
    position = models.CharField(max_length=100)
    company = models.CharField(max_length=200)
    phone = models.CharField(max_length=15, blank=True)
    address = models.TextField(blank=True)
    specialization = models.CharField(max_length=200, blank=True)
    years_experience = models.IntegerField(default=0, validators=[MinValueValidator(0)])
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.user.get_full_name()} - {self.position} at {self.company}"


class QualityControl(models.Model):
    """Quality control records for drugs"""
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('in_progress', 'In Progress'),
        ('passed', 'Passed'),
        ('failed', 'Failed'),
        ('retest', 'Retest Required'),
    ]
    
    drug = models.ForeignKey('drugs.Drug', on_delete=models.CASCADE, related_name='quality_controls')
    batch_number = models.CharField(max_length=50)
    tested_by = models.ForeignKey(User, on_delete=models.CASCADE)
    test_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    test_results = models.TextField()
    specifications = models.TextField(help_text="Quality specifications")
    deviations = models.TextField(blank=True, help_text="Any deviations from specifications")
    corrective_actions = models.TextField(blank=True)
    approved_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='approved_qc', null=True, blank=True)
    approved_at = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        ordering = ['-test_date']
    
    def __str__(self):
        return f"{self.drug.name} - Batch {self.batch_number}"


class ManufacturingRecord(models.Model):
    """Manufacturing records for drugs"""
    drug = models.ForeignKey('drugs.Drug', on_delete=models.CASCADE, related_name='manufacturing_records')
    batch_number = models.CharField(max_length=50)
    production_date = models.DateField()
    quantity_produced = models.IntegerField(validators=[MinValueValidator(1)])
    unit_of_measure = models.CharField(max_length=20, default='units')
    production_manager = models.ForeignKey(User, on_delete=models.CASCADE)
    raw_materials = models.TextField(help_text="List of raw materials used")
    equipment_used = models.TextField()
    environmental_conditions = models.TextField(blank=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-production_date']
    
    def __str__(self):
        return f"{self.drug.name} - Batch {self.batch_number}"


class RegulatoryCompliance(models.Model):
    """Regulatory compliance tracking"""
    COMPLIANCE_TYPES = [
        ('fda', 'FDA Compliance'),
        ('ema', 'EMA Compliance'),
        ('who', 'WHO Guidelines'),
        ('local', 'Local Regulations'),
    ]
    
    drug = models.ForeignKey('drugs.Drug', on_delete=models.CASCADE, related_name='compliance_records')
    compliance_type = models.CharField(max_length=10, choices=COMPLIANCE_TYPES)
    regulation_reference = models.CharField(max_length=200)
    compliance_status = models.BooleanField(default=True)
    last_review_date = models.DateField()
    next_review_date = models.DateField()
    reviewed_by = models.ForeignKey(User, on_delete=models.CASCADE)
    comments = models.TextField(blank=True)
    documents = models.TextField(blank=True, help_text="Reference to compliance documents")
    
    class Meta:
        ordering = ['-last_review_date']
    
    def __str__(self):
        return f"{self.drug.name} - {self.get_compliance_type_display()}"


class IndustryReport(models.Model):
    """Industry reports and analytics"""
    REPORT_TYPES = [
        ('production', 'Production Report'),
        ('quality', 'Quality Report'),
        ('compliance', 'Compliance Report'),
        ('inventory', 'Inventory Report'),
        ('analytics', 'Analytics Report'),
    ]
    
    title = models.CharField(max_length=200)
    report_type = models.CharField(max_length=20, choices=REPORT_TYPES)
    generated_by = models.ForeignKey(User, on_delete=models.CASCADE)
    generated_at = models.DateTimeField(auto_now_add=True)
    period_start = models.DateField()
    period_end = models.DateField()
    summary = models.TextField()
    detailed_data = models.TextField(help_text="JSON or detailed report data")
    recommendations = models.TextField(blank=True)
    
    class Meta:
        ordering = ['-generated_at']
    
    def __str__(self):
        return f"{self.title} - {self.get_report_type_display()}"
