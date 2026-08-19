from django import forms
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Submit
from .models import QuizAttempt, QuizAnswer


class QuizAttemptForm(forms.ModelForm):
    class Meta:
        model = QuizAttempt
        fields = []  # This form will be dynamically generated based on quiz questions
    
    def __init__(self, quiz, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.quiz = quiz
        
        # Add fields for each question
        for question in quiz.questions.all():
            if question.question_type == 'multiple_choice':
                choices = [(option.id, option.option_text) for option in question.options.all()]
                self.fields[f'question_{question.id}'] = forms.ChoiceField(
                    choices=choices,
                    widget=forms.RadioSelect,
                    label=question.question_text,
                    required=False
                )
            elif question.question_type == 'true_false':
                self.fields[f'question_{question.id}'] = forms.ChoiceField(
                    choices=[('true', 'True'), ('false', 'False')],
                    widget=forms.RadioSelect,
                    label=question.question_text,
                    required=False
                )
            elif question.question_type == 'short_answer':
                self.fields[f'question_{question.id}'] = forms.CharField(
                    widget=forms.TextInput(attrs={'class': 'form-control'}),
                    label=question.question_text,
                    required=False
                )
        
        self.helper = FormHelper()
        self.helper.layout = Layout(
            Submit('submit', 'Submit Quiz', css_class='btn btn-primary')
        )
