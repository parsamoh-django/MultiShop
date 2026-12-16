from django import forms
from django.core import validators


def start_with_0(value):
    if value[0] != '0':
        raise forms.ValidationError('Phone should start with 0')

class LoginForm(forms.Form):
    username = forms.CharField(widget=forms.TextInput(attrs={'class': "form-control"}), validators=[validators.MaxLengthValidator(70)])
    password = forms.CharField(widget=forms.PasswordInput(attrs={'class': "form-control"}))




class OtpLoginForm(forms.Form):
    phone = forms.CharField(widget=forms.TextInput(attrs={'class': "form-control"}),validators=[validators.MaxLengthValidator(11), validators.MinLengthValidator(11), start_with_0])



class CheckOtpForm(forms.Form):
    code = forms.CharField(widget=forms.TextInput(attrs={'class': "form-control"}),validators=[validators.MaxLengthValidator(4)])