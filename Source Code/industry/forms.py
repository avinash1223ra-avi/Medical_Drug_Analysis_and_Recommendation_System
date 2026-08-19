from django import forms
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Submit, Row, Column
from .models import IndustryProfile, QualityControl, ManufacturingRecord, RegulatoryCompliance, IndustryReport


class IndustryProfileForm(forms.ModelForm):
    class Meta:
        model = IndustryProfile
        fields = [
            'employee_id', 'department', 'position', 'company', 'phone',
            'address', 'specialization', 'years_experience'
        ]
        widgets = {
            'address': forms.Textarea(attrs={'rows': 3}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.layout = Layout(
            Row(
                Column('employee_id', css_class='form-group col-md-6 mb-0'),
                Column('company', css_class='form-group col-md-6 mb-0'),
                css_class='form-row'
            ),
            Row(
                Column('department', css_class='form-group col-md-6 mb-0'),
                Column('position', css_class='form-group col-md-6 mb-0'),
                css_class='form-row'
            ),
            Row(
                Column('phone', css_class='form-group col-md-6 mb-0'),
                Column('years_experience', css_class='form-group col-md-6 mb-0'),
                css_class='form-row'
            ),
            'specialization',
            'address',
            Submit('submit', 'Save Profile', css_class='btn btn-primary')
        )


class QualityControlForm(forms.ModelForm):
    class Meta:
        model = QualityControl
        fields = [
            'drug', 'batch_number', 'test_results', 'specifications',
            'deviations', 'corrective_actions', 'status'
        ]
        widgets = {
            'test_results': forms.Textarea(attrs={'rows': 4}),
            'specifications': forms.Textarea(attrs={'rows': 3}),
            'deviations': forms.Textarea(attrs={'rows': 3}),
            'corrective_actions': forms.Textarea(attrs={'rows': 3}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.layout = Layout(
            Row(
                Column('drug', css_class='form-group col-md-6 mb-0'),
                Column('batch_number', css_class='form-group col-md-6 mb-0'),
                css_class='form-row'
            ),
            'test_results',
            'specifications',
            'deviations',
            'corrective_actions',
            'status',
            Submit('submit', 'Save Quality Control Record', css_class='btn btn-primary')
        )


class ManufacturingRecordForm(forms.ModelForm):
    class Meta:
        model = ManufacturingRecord
        fields = [
            'drug', 'batch_number', 'production_date', 'quantity_produced',
            'unit_of_measure', 'raw_materials', 'equipment_used',
            'environmental_conditions', 'notes'
        ]
        widgets = {
            'production_date': forms.DateInput(attrs={'type': 'date'}),
            'raw_materials': forms.Textarea(attrs={'rows': 3}),
            'equipment_used': forms.Textarea(attrs={'rows': 3}),
            'environmental_conditions': forms.Textarea(attrs={'rows': 2}),
            'notes': forms.Textarea(attrs={'rows': 3}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.layout = Layout(
            Row(
                Column('drug', css_class='form-group col-md-6 mb-0'),
                Column('batch_number', css_class='form-group col-md-6 mb-0'),
                css_class='form-row'
            ),
            Row(
                Column('production_date', css_class='form-group col-md-6 mb-0'),
                Column('quantity_produced', css_class='form-group col-md-6 mb-0'),
                css_class='form-row'
            ),
            'unit_of_measure',
            'raw_materials',
            'equipment_used',
            'environmental_conditions',
            'notes',
            Submit('submit', 'Save Manufacturing Record', css_class='btn btn-primary')
        )


class ComplianceForm(forms.ModelForm):
    class Meta:
        model = RegulatoryCompliance
        fields = [
            'drug', 'compliance_type', 'regulation_reference', 'compliance_status',
            'last_review_date', 'next_review_date', 'comments', 'documents'
        ]
        widgets = {
            'last_review_date': forms.DateInput(attrs={'type': 'date'}),
            'next_review_date': forms.DateInput(attrs={'type': 'date'}),
            'comments': forms.Textarea(attrs={'rows': 3}),
            'documents': forms.Textarea(attrs={'rows': 2}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.layout = Layout(
            Row(
                Column('drug', css_class='form-group col-md-6 mb-0'),
                Column('compliance_type', css_class='form-group col-md-6 mb-0'),
                css_class='form-row'
            ),
            'regulation_reference',
            'compliance_status',
            Row(
                Column('last_review_date', css_class='form-group col-md-6 mb-0'),
                Column('next_review_date', css_class='form-group col-md-6 mb-0'),
                css_class='form-row'
            ),
            'comments',
            'documents',
            Submit('submit', 'Save Compliance Record', css_class='btn btn-primary')
        )


class ReportForm(forms.ModelForm):
    class Meta:
        model = IndustryReport
        fields = [
            'title', 'report_type', 'period_start', 'period_end',
            'summary', 'recommendations'
        ]
        widgets = {
            'period_start': forms.DateInput(attrs={'type': 'date'}),
            'period_end': forms.DateInput(attrs={'type': 'date'}),
            'summary': forms.Textarea(attrs={'rows': 4}),
            'recommendations': forms.Textarea(attrs={'rows': 3}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.layout = Layout(
            'title',
            'report_type',
            Row(
                Column('period_start', css_class='form-group col-md-6 mb-0'),
                Column('period_end', css_class='form-group col-md-6 mb-0'),
                css_class='form-row'
            ),
            'summary',
            'recommendations',
            Submit('submit', 'Generate Report', css_class='btn btn-primary')
        )
