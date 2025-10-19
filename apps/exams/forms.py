from django import forms
from django.forms import inlineformset_factory
from .models import Exam, ExamQuestion, ExamAssignment

class ExamForm(forms.ModelForm):
    """Form for creating/updating exams."""
    class Meta:
        model = Exam
        fields = ['title', 'subject', 'training_session', 'max_marks', 'duration_minutes', 'passing_percentage', 'description']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g., Commercial Truck Driver License Exam'
            }),
            'subject': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g., Vehicle Inspection & Safety'
            }),
            'training_session': forms.Select(attrs={'class': 'form-select'}),
            'max_marks': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': '1',
                'placeholder': '100'
            }),
            'duration_minutes': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': '1',
                'placeholder': '60'
            }),
            'passing_percentage': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': '0',
                'max': '100',
                'placeholder': '40'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Add exam instructions, guidelines, or description here...'
            }),
        }

class ExamQuestionForm(forms.ModelForm):
    """Form for exam questions with enhanced validation."""
    class Meta:
        model = ExamQuestion
        fields = ['section', 'question_number', 'question_text', 'question_type', 'marks', 'options', 'correct_answer']
        widgets = {
            'section': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g., Section 1: Vehicle Inspection & Safety'
            }),
            'question_number': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': '1'
            }),
            'question_text': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Enter the question text here...'
            }),
            'question_type': forms.Select(attrs={'class': 'form-select'}),
            'marks': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': '1',
                'value': '1'
            }),
            'options': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 2,
                'placeholder': 'For MCQ: ["A","B","C","D"]\nFor True/False: ["True","False"]'
            }),
            'correct_answer': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g., A or True'
            }),
        }

    def clean_options(self):
        """Validate options are valid JSON."""
        options = self.cleaned_data.get('options')
        question_type = self.cleaned_data.get('question_type')

        if question_type in ['mcq', 'true_false'] and options:
            import json
            try:
                json.loads(options)
            except json.JSONDecodeError:
                raise forms.ValidationError('Options must be valid JSON. Example: ["A","B","C","D"]')
        return options

ExamQuestionFormSet = inlineformset_factory(
    Exam,
    ExamQuestion,
    form=ExamQuestionForm,
    extra=1,
    can_delete=True,
    min_num=1,
    validate_min=True
)

class ExamAssignmentForm(forms.ModelForm):
    """Form for assigning exams to drevas."""
    class Meta:
        model = ExamAssignment
        fields = ['dreva', 'due_date']
        widgets = {
            'dreva': forms.Select(attrs={'class': 'form-select'}),
            'due_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
        }

class BulkExamAssignmentForm(forms.Form):
    """Form for bulk assigning exams to multiple drevas."""
    drevas = forms.ModelMultipleChoiceField(
        queryset=None,
        widget=forms.CheckboxSelectMultiple,
        label="Select Drevas",
        required=True,
        error_messages={
            'required': 'Please select at least one dreva to assign the exam to.'
        }
    )
    due_date = forms.DateField(
        widget=forms.DateInput(attrs={
            'class': 'form-control',
            'type': 'date'
        }),
        required=False,
        label='Due Date (Optional)',
        help_text='Set a deadline for completing the exam'
    )

    def __init__(self, *args, **kwargs):
        drevas_queryset = kwargs.pop('drevas_queryset', None)
        super().__init__(*args, **kwargs)
        if drevas_queryset:
            self.fields['drevas'].queryset = drevas_queryset.order_by('first_name', 'last_name')
