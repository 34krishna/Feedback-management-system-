from django import forms
from django.contrib.auth.forms import UserCreationForm,AuthenticationForm
from django.contrib.auth import get_user_model
from .models import TeamMember




User = get_user_model()
class RegisterForm(UserCreationForm):
    class Meta:
        model=User
        # fields = '__all__'
        fields = ['username','email','password1','password2'] 


class LoginForm(AuthenticationForm):
    username = forms.CharField(max_length=65)
    password = forms.CharField(max_length=65, widget=forms.PasswordInput)





