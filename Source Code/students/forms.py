from django import forms
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Submit, Row, Column
from .models import StudentProfile, StudentNote


class StudentProfileForm(forms.ModelForm):
    class Meta:
        model = StudentProfile
        fields = [
            'student_id', 'course', 'semester', 'phone', 'address', 'date_of_birth'
        ]
        widgets = {
            'address': forms.Textarea(attrs={'rows': 3}),
            'date_of_birth': forms.DateInput(attrs={'type': 'date'}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.layout = Layout(
            Row(
                Column('student_id', css_class='form-group col-md-6 mb-0'),
                Column('course', css_class='form-group col-md-6 mb-0'),
                css_class='form-row'
            ),
            Row(
                Column('semester', css_class='form-group col-md-6 mb-0'),
                Column('phone', css_class='form-group col-md-6 mb-0'),
                css_class='form-row'
            ),
            'date_of_birth',
            'address',
            Submit('submit', 'Save Profile', css_class='btn btn-primary')
        )


class StudentNoteForm(forms.ModelForm):
    class Meta:
        model = StudentNote
        fields = ['title', 'content']
        widgets = {
            'content': forms.Textarea(attrs={'rows': 6}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.layout = Layout(
            'title',
            'content',
            Submit('submit', 'Save Note', css_class='btn btn-primary')
        )
