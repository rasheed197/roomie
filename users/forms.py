# users/forms.py
from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.forms import AuthenticationForm


class UserRegistrationForm(UserCreationForm):
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={'class': 'form-control', 'id': 'email-input', 'placeholder': 'Enter your email'}),
        help_text=None,
        error_messages={
            'required': 'Please enter your email address.',
            'invalid': 'Enter a valid email address.',
            'unique': 'An account with this email already exists.'
        }
    )
    username = forms.CharField(
        widget=forms.TextInput(attrs={'class': 'form-control', 'id': 'username-input', 'placeholder': 'Enter your username'}),
        help_text=None,
        error_messages={
            'required': 'Please enter a username.',
            'invalid': 'Enter a valid username.',
            'unique': 'This username is already taken.'
        }
    )
    password1 = forms.CharField(
        widget=forms.PasswordInput(attrs={'class': 'password', 'id': 'password1-input', 'placeholder': 'Enter your password'}),
        help_text=None,
        error_messages={
            'required': 'Please enter a password.',
        }
    )
    password2 = forms.CharField(
        widget=forms.PasswordInput(attrs={'class': 'password', 'id': 'password2-input', 'placeholder': 'Confirm password'}),
        help_text=None,
        error_messages={
            'required': 'Please confirm your password.',
            'invalid': 'Passwords do not match.'
        }
    )
        
    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError('An account with this email already exists.')
        return email
    
    
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']
