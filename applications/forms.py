
from django import forms
from .models import Application


class ApplicationForm(forms.ModelForm):

    class Meta:
        model = Application

        fields = ['resume']

        widgets = {
            'resume': forms.FileInput(
                attrs={
                    'class': 'form-control',
                    'accept': '.pdf,.doc,.docx'
                }
            )
        }

    def clean_resume(self):

        resume = self.cleaned_data['resume']

        allowed_extensions = ['pdf', 'doc', 'docx']

        extension = resume.name.split('.')[-1].lower()

        if extension not in allowed_extensions:
            raise forms.ValidationError(
                'Only PDF, DOC and DOCX files are allowed.'
            )

        if resume.size > 5 * 1024 * 1024:
            raise forms.ValidationError(
                'Resume size must be below 5 MB.'
            )

        return resume
