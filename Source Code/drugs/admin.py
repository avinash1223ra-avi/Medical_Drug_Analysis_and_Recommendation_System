from django.contrib import admin
from .models import DrugCategory, Drug, DrugAnalysis, DrugImage


@admin.register(DrugCategory)
class DrugCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'description', 'created_at']
    search_fields = ['name', 'description']
    list_filter = ['created_at']


@admin.register(Drug)
class DrugAdmin(admin.ModelAdmin):
    list_display = ['name', 'generic_name', 'category', 'manufacturer', 'strength', 'is_active', 'created_at']
    list_filter = ['category', 'manufacturer', 'is_active', 'created_at']
    search_fields = ['name', 'generic_name', 'manufacturer', 'indication']
    readonly_fields = ['created_at', 'updated_at']
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'generic_name', 'category', 'manufacturer')
        }),
        ('Drug Details', {
            'fields': ('dosage_form', 'strength', 'description', 'indication')
        }),
        ('Safety Information', {
            'fields': ('contraindications', 'side_effects', 'interactions', 'storage_conditions')
        }),
        ('Metadata', {
            'fields': ('created_by', 'is_active', 'created_at', 'updated_at')
        }),
    )


@admin.register(DrugAnalysis)
class DrugAnalysisAdmin(admin.ModelAdmin):
    list_display = ['drug', 'analysis_type', 'performed_by', 'analysis_date', 'is_passed']
    list_filter = ['analysis_type', 'is_passed', 'analysis_date']
    search_fields = ['drug__name', 'performed_by__username', 'conclusion']
    readonly_fields = ['analysis_date']
    fieldsets = (
        ('Analysis Information', {
            'fields': ('drug', 'analysis_type', 'performed_by', 'analysis_date')
        }),
        ('Results', {
            'fields': ('results', 'methodology', 'equipment_used', 'conclusion', 'is_passed')
        }),
        ('Additional Notes', {
            'fields': ('notes',)
        }),
    )


@admin.register(DrugImage)
class DrugImageAdmin(admin.ModelAdmin):
    list_display = ['drug', 'caption', 'uploaded_by', 'uploaded_at']
    list_filter = ['uploaded_at']
    search_fields = ['drug__name', 'caption']
    readonly_fields = ['uploaded_at']
