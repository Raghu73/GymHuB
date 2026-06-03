from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from members.models import Memberprofile

class RegisterForm(UserCreationForm):
    email=forms.EmailField(required=True)
    first_name=forms.CharField(max_length=50, required=True)
    last_name=forms.CharField(max_length=50, required=True)

    class Meta:
        model=User
        fields = ['username','first_name','last_name','email','password1','password2']

class ProfileForm(forms.ModelForm):
    class Meta:
        model  = Memberprofile
        fields = ['phone','gender','date_of_birth','height_cm','weight_kg','fitness_level','goal','bio']
        widgets = {
            'date_of_birth': forms.DateInput(attrs={'type': 'date'}),
            'bio': forms.Textarea(attrs={'rows': 3}),
        }       