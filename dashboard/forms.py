# forms.py
from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser
from dashboard.models import Users

class UsersForm(forms.ModelForm):
    class Meta:
        model = Users
        fields = [ "name" , "email" , "password" , "contact_no"]

class SignUpForm(UserCreationForm):
    email = forms.EmailField(required=True)
    
    class Meta:
        model = CustomUser
        fields = ('username', 'email', 'password1', 'password2')