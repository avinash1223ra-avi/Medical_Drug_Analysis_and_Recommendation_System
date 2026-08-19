"""
Drug Analyzer System - Forms Module

This module defines Django forms for user input handling and validation:
    - CustomUserCreationForm: Enhanced user registration with user type selection
    - DrugForm: Drug creation and editing forms
    - DrugAnalysisForm: Laboratory analysis result submission
    - AdminLoginForm: Separate admin authentication form
    - AdminProfileForm: Admin profile management
    - AdminPasswordChangeForm: Secure password changes

All forms use django-crispy-forms for Bootstrap styling and improved UX.
Input validation and error handling are implemented throughout.

Author: [Your Name]
Date: 2024
License: Educational Purpose
"""
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Submit, Row, Column
from .models import Drug, DrugAnalysis, Prescription, Admin


class CustomUserCreationForm(UserCreationForm):
    """
    Custom user registration form with extended fields.
    
    This form extends Django's default UserCreationForm to include:
    - First and last name fields
    - Email address
    - User type selection (Student or Industry Professional)
    
    The form automatically creates appropriate user profiles based on selection.
    """
    first_name = forms.CharField(max_length=30, required=True)
    last_name = forms.CharField(max_length=30, required=True)
    email = forms.EmailField(required=True)
    user_type = forms.ChoiceField(
        choices=[
            ('student', 'Student'),
            ('industry', 'Industry Professional'),
        ],
        required=True,
        widget=forms.Select(attrs={'class': 'form-select'})
    )

    class Meta:
        model = User
        fields = ('username', 'first_name', 'last_name', 'email', 'password1', 'password2')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.layout = Layout(
            Row(
                Column('first_name', css_class='form-group col-md-6 mb-0'),
                Column('last_name', css_class='form-group col-md-6 mb-0'),
                css_class='form-row'
            ),
            'username',
            'email',
            'password1',
            'password2',
            'user_type',
            Submit('submit', 'Create Account', css_class='btn btn-success')
        )

    def save(self, commit=True):
        user = super().save(commit=False)
        user.first_name = self.cleaned_data['first_name']
        user.last_name = self.cleaned_data['last_name']
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
        return user


class DrugForm(forms.ModelForm):
    class Meta:
        model = Drug
        fields = [
            'name', 'generic_name', 'category', 'description', 'dosage_form',
            'strength', 'manufacturer', 'indication', 'contraindications',
            'side_effects', 'interactions', 'storage_conditions'
        ]
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
            'indication': forms.Textarea(attrs={'rows': 3}),
            'contraindications': forms.Textarea(attrs={'rows': 3}),
            'side_effects': forms.Textarea(attrs={'rows': 3}),
            'interactions': forms.Textarea(attrs={'rows': 3}),
            'storage_conditions': forms.Textarea(attrs={'rows': 2}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.layout = Layout(
            Row(
                Column('name', css_class='form-group col-md-6 mb-0'),
                Column('generic_name', css_class='form-group col-md-6 mb-0'),
                css_class='form-row'
            ),
            Row(
                Column('category', css_class='form-group col-md-6 mb-0'),
                Column('manufacturer', css_class='form-group col-md-6 mb-0'),
                css_class='form-row'
            ),
            Row(
                Column('dosage_form', css_class='form-group col-md-6 mb-0'),
                Column('strength', css_class='form-group col-md-6 mb-0'),
                css_class='form-row'
            ),
            'description',
            'indication',
            'contraindications',
            'side_effects',
            'interactions',
            'storage_conditions',
            Submit('submit', 'Save Drug', css_class='btn btn-primary')
        )


class DrugAnalysisForm(forms.ModelForm):
    class Meta:
        model = DrugAnalysis
        fields = [
            'analysis_type', 'results', 'methodology', 'equipment_used',
            'conclusion', 'is_passed', 'notes'
        ]
        widgets = {
            'results': forms.Textarea(attrs={'rows': 4}),
            'methodology': forms.Textarea(attrs={'rows': 3}),
            'conclusion': forms.Textarea(attrs={'rows': 3}),
            'notes': forms.Textarea(attrs={'rows': 2}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.layout = Layout(
            'analysis_type',
            'results',
            Row(
                Column('methodology', css_class='form-group col-md-6 mb-0'),
                Column('equipment_used', css_class='form-group col-md-6 mb-0'),
                css_class='form-row'
            ),
            'conclusion',
            'is_passed',
            'notes',
            Submit('submit', 'Save Analysis', css_class='btn btn-primary')
        )


class AdminLoginForm(forms.Form):
    """Admin login form - separate from user authentication"""
    username = forms.CharField(
        max_length=150,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Admin Username',
            'autocomplete': 'username'
        })
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Admin Password',
            'autocomplete': 'current-password'
        })
    )
    remember_me = forms.BooleanField(
        required=False,
        widget=forms.CheckboxInput(attrs={'class': 'form-check-input'})
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_method = 'post'
        self.helper.form_class = 'admin-login-form'
        self.helper.layout = Layout(
            'username',
            'password',
            'remember_me',
            Submit('submit', 'Login as Admin', css_class='btn btn-danger btn-lg w-100')
        )

    def clean(self):
        cleaned_data = super().clean()
        username = cleaned_data.get('username')
        password = cleaned_data.get('password')

        if username and password:
            admin = Admin.authenticate(username=username, password=password)
            if not admin:
                raise forms.ValidationError('Invalid admin credentials.')
            cleaned_data['admin'] = admin

        return cleaned_data


class AdminProfileForm(forms.ModelForm):
    """Admin profile update form"""
    class Meta:
        model = Admin
        fields = ['first_name', 'last_name', 'email']
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_method = 'post'
        self.helper.layout = Layout(
            Row(
                Column('first_name', css_class='form-group col-md-6 mb-0'),
                Column('last_name', css_class='form-group col-md-6 mb-0'),
                css_class='form-row'
            ),
            'email',
            Submit('submit', 'Update Profile', css_class='btn btn-success')
        )


class AdminPasswordChangeForm(forms.Form):
    """Admin password change form"""
    current_password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Current Password'
        })
    )
    new_password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'New Password'
        })
    )
    confirm_password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Confirm New Password'
        })
    )

    def __init__(self, admin, *args, **kwargs):
        self.admin = admin
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_method = 'post'
        self.helper.layout = Layout(
            'current_password',
            'new_password',
            'confirm_password',
            Submit('submit', 'Change Password', css_class='btn btn-warning')
        )

    def clean(self):
        cleaned_data = super().clean()
        current_password = cleaned_data.get('current_password')
        new_password = cleaned_data.get('new_password')
        confirm_password = cleaned_data.get('confirm_password')

        if not self.admin.check_password(current_password):
            raise forms.ValidationError('Current password is incorrect.')

        if new_password != confirm_password:
            raise forms.ValidationError('New passwords do not match.')

        if len(new_password) < 8:
            raise forms.ValidationError('Password must be at least 8 characters long.')

        return cleaned_data



class PrescriptionUploadForm(forms.ModelForm):
    """Form for uploading prescriptions with patient information"""
    class Meta:
        model = Prescription
        fields = [
            'patient_name', 'patient_email', 'patient_phone', 'patient_age', 'patient_gender',
            'prescription_image', 'doctor_name', 'hospital_name', 'prescription_date',
            'medical_conditions', 'special_instructions',
            'delivery_address', 'delivery_pincode', 'delivery_city', 'delivery_state'
        ]
        widgets = {
            'patient_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Full Name'}),
            'patient_email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'email@example.com'}),
            'patient_phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+91-XXXXXXXXXX'}),
            'patient_age': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Age'}),
            'patient_gender': forms.Select(attrs={'class': 'form-select'}),
            'prescription_image': forms.FileInput(attrs={'class': 'form-control', 'accept': 'image/*'}),
            'doctor_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Dr. Name (Optional)'}),
            'hospital_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Hospital/Clinic Name (Optional)'}),
            'prescription_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'medical_conditions': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Any known medical conditions (Optional)'}),
            'special_instructions': forms.Textarea(attrs={'class': 'form-control', 'rows': 2, 'placeholder': 'Any special instructions (Optional)'}),
            'delivery_address': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Complete delivery address'}),
            'delivery_pincode': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Pincode'}),
            'delivery_city': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'City'}),
            'delivery_state': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'State'}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_method = 'post'
        self.helper.form_enctype = 'multipart/form-data'
        self.helper.layout = Layout(
            Row(
                Column('patient_name', css_class='form-group col-md-6 mb-3'),
                Column('patient_email', css_class='form-group col-md-6 mb-3'),
                css_class='form-row'
            ),
            Row(
                Column('patient_phone', css_class='form-group col-md-4 mb-3'),
                Column('patient_age', css_class='form-group col-md-4 mb-3'),
                Column('patient_gender', css_class='form-group col-md-4 mb-3'),
                css_class='form-row'
            ),
            'prescription_image',
            Row(
                Column('doctor_name', css_class='form-group col-md-6 mb-3'),
                Column('hospital_name', css_class='form-group col-md-6 mb-3'),
                css_class='form-row'
            ),
            'prescription_date',
            'medical_conditions',
            'special_instructions',
            'delivery_address',
            Row(
                Column('delivery_pincode', css_class='form-group col-md-4 mb-3'),
                Column('delivery_city', css_class='form-group col-md-4 mb-3'),
                Column('delivery_state', css_class='form-group col-md-4 mb-3'),
                css_class='form-row'
            ),
            Submit('submit', 'Upload Prescription', css_class='btn btn-success btn-lg w-100')
        )
