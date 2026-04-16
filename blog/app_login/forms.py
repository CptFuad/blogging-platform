from django import forms
from django.contrib.auth.forms import UserCreationForm,UserChangeForm
from django.contrib.auth.models import User
from app_login.models import userprofile

class SignUpForm(UserCreationForm):
    email=forms.EmailField(label="Email Address",required=True)
    class Meta:
        model=User
        fields=('username','email','password1','password2')

class changeProfile(UserChangeForm):
    class Meta:
        model=User
        fields=('username','email','first_name','last_name','password')

class profilepic(forms.ModelForm):
    class Meta:
        model=userprofile
        fields=['profile_pic']