from django.contrib import admin
from .models import IndustryProfile, QualityControl, ManufacturingRecord, RegulatoryCompliance, IndustryReport


@admin.register(IndustryProfile)
class IndustryProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'employee_id', 'position', 'company', 'department', 'years_experience']
    list_filter = ['company', 'department', 'position', 'created_at']
    search_fields = ['user__username', 'user__first_name', 'user__last_name', 'employee_id', 'company']
    readonly_fields = ['created_at']


@admin.register(QualityControl)
class QualityControlAdmin(admin.ModelAdmin):
    list_display = ['drug', 'batch_number', 'tested_by', 'status', 'test_date', 'approved_by']
    list_filter = ['status', 'test_date', 'drug__category']
    search_fields = ['drug__name', 'batch_number', 'tested_by__username']
    readonly_fields = ['test_date']
    fieldsets = (
        ('Basic Information', {
            'fields': ('drug', 'batch_number', 'tested_by', 'test_date')
        }),
        ('Test Details', {
            'fields': ('status', 'test_results', 'specifications', 'deviations')
        }),
        ('Approval', {
            'fields': ('corrective_actions', 'approved_by', 'approved_at')
        }),
    )


@admin.register(ManufacturingRecord)
class ManufacturingRecordAdmin(admin.ModelAdmin):
    list_display = ['drug', 'batch_number', 'production_date', 'quantity_produced', 'production_manager']
    list_filter = ['production_date', 'drug__category']
    search_fields = ['drug__name', 'batch_number', 'production_manager__username']
    readonly_fields = ['created_at']
    fieldsets = (
        ('Production Information', {
            'fields': ('drug', 'batch_number', 'production_date', 'quantity_produced', 'unit_of_measure')
        }),
        ('Production Details', {
            'fields': ('production_manager', 'raw_materials', 'equipment_used', 'environmental_conditions')
        }),
        ('Additional Information', {
            'fields': ('notes', 'created_at')
        }),
    )


@admin.register(RegulatoryCompliance)
class RegulatoryComplianceAdmin(admin.ModelAdmin):
    list_display = ['drug', 'compliance_type', 'regulation_reference', 'compliance_status', 'last_review_date']
    list_filter = ['compliance_type', 'compliance_status', 'last_review_date']
    search_fields = ['drug__name', 'regulation_reference', 'reviewed_by__username']
    fieldsets = (
        ('Compliance Information', {
            'fields': ('drug', 'compliance_type', 'regulation_reference', 'compliance_status')
        }),
        ('Review Schedule', {
            'fields': ('last_review_date', 'next_review_date', 'reviewed_by')
        }),
        ('Additional Information', {
            'fields': ('comments', 'documents')
        }),
    )


@admin.register(IndustryReport)
class IndustryReportAdmin(admin.ModelAdmin):
    list_display = ['title', 'report_type', 'generated_by', 'generated_at', 'period_start', 'period_end']
    list_filter = ['report_type', 'generated_at']
    search_fields = ['title', 'generated_by__username']
    readonly_fields = ['generated_at']
    fieldsets = (
        ('Report Information', {
            'fields': ('title', 'report_type', 'generated_by', 'generated_at')
        }),
        ('Period', {
            'fields': ('period_start', 'period_end')
        }),
        ('Content', {
            'fields': ('summary', 'detailed_data', 'recommendations')
        }),
    )
