from django import forms
from django.contrib.auth.models import User

class RegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)  # hides password input

    class Meta:
        model = User
        fields = ['username', 'email', 'password']  # fields user will fill
from django import forms
from .models import StudyRecord

class StudyRecordForm(forms.ModelForm):
    class Meta:
        model = StudyRecord
        fields = ['subject', 'year', 'score', 'total_questions']
        widgets = {
            'year': forms.NumberInput(attrs={'min': 1978, 'max': 2025}),
            'score': forms.NumberInput(attrs={'min': 0}),
            'total_questions': forms.NumberInput(attrs={'min': 1}),
        }



from django import forms
from .models import StudyRecord

class StudyRecordForm(forms.ModelForm):
    class Meta:
        model = StudyRecord
        fields = ['subject', 'year', 'score', 'total_questions']

    # Custom validation
    def clean_year(self):
        year = self.cleaned_data['year']
        if year < 1978 or year > 2025:
            raise forms.ValidationError("Year must be between 1978 and 2025.")
        return year

    def clean_total_questions(self):
        total = self.cleaned_data['total_questions']
        if total < 40 or total > 100:
            raise forms.ValidationError("Total questions must be between 40 and 100.")
        return total

    def clean_score(self):
        score = self.cleaned_data['score']
        total = self.cleaned_data.get('total_questions')
        if total and score > total:
            raise forms.ValidationError("Score cannot exceed total questions.")
        return score


from django import forms
from .models import Profile

class ProfilePictureForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['profile_picture']
