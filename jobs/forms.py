
from django import forms
from .models import Job


class JobForm(forms.ModelForm):

    class Meta:
        model = Job

        fields = [
            'title',
            'company',
            'description',
            'location',
            'salary',
            'job_type'
        ]

        widgets = {
            'description': forms.Textarea(
                attrs={'rows': 4}
            ),
        }

    def __init__(self, *args, **kwargs):

        super().__init__(*args, **kwargs)

        for field_name, field in self.fields.items():

            if field_name == 'job_type':
                field.widget.attrs['class'] = 'form-select'

            elif field_name == 'description':
                field.widget.attrs['class'] = 'form-control'

            else:
                field.widget.attrs['class'] = 'form-control'

        self.fields['salary'].min_value = 1

    def clean_salary(self):

        salary = self.cleaned_data['salary']

        if salary <= 0:
            raise forms.ValidationError(
                'Salary must be greater than zero.'
            )

        return salary

    def clean_title(self):

        title = self.cleaned_data['title']

        if len(title.strip()) < 3:
            raise forms.ValidationError(
                'Job title must contain at least 3 characters.'
            )

        return title
