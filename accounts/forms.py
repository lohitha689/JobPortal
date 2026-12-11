
from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User


class RegisterForm(UserCreationForm):

    email = forms.EmailField(
        required=True,
        error_messages={
            'required': 'Email address is required.',
            'invalid': 'Enter a valid email address.'
        }
    )

    phone = forms.CharField(
        required=True,
        min_length=10,
        max_length=15,
        error_messages={
            'required': 'Phone number is required.',
            'min_length': 'Enter at least 10 digits.'
        }
    )

    class Meta:
        model = User

        fields = [
            'username',
            'email',
            'phone',
            'role',
            'password1',
            'password2'
        ]

    def __init__(self, *args, **kwargs):

        super().__init__(*args, **kwargs)

        for field_name, field in self.fields.items():

            if field_name == 'role':
                field.widget.attrs.update({
                    'class': 'form-select'
                })

            else:
                field.widget.attrs.update({
                    'class': 'form-control'
                })

            field.widget.attrs['placeholder'] = (
                'Enter ' + (field.label or field_name.replace('_', ' ').title())
            )

        self.fields['phone'].widget.attrs.update({
            'pattern': '[0-9]{10,15}',
            'title': 'Enter 10 to 15 digits'
        })

        self.fields['email'].widget.attrs.update({
            'type': 'email'
        })

    def clean_phone(self):

        phone = self.cleaned_data['phone']

        if not phone.isdigit():
            raise forms.ValidationError(
                'Phone number must contain digits only.'
            )

        return phone

    def clean_email(self):

        email = self.cleaned_data['email']

        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                'This email is already registered.'
            )

        return email
