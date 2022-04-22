from django import forms
from django.forms import ModelForm
from django.contrib.auth.forms import UserCreationForm
from .models import (Bidang_K3, Lhpp, Company, Equipment, Riksa, Suket)
#    Equipment, )


class LoginForm(forms.Form):
#   username = forms.CharField(max_length = 100)
   email = forms.EmailField
   password = forms.CharField(widget = forms.PasswordInput())
   
class RegisterForm(forms.Form):
   username = forms.CharField(max_length = 100)
   email = forms.EmailField
   password = forms.CharField(widget = forms.PasswordInput())

class LhppForm(forms.ModelChoiceField):
   class Meta:
      model = Lhpp
      fields = ('number', 'name', 'equipment_category', 'objek', 'file')


#### StudyBud
# from django.forms import ModelForm
# from django.contrib.auth.forms import UserCreationForm
# from .models import Room, User
# 
# 
# class MyUserCreationForm(UserCreationForm):
#     class Meta:
#         model = User
#         fields = ['name', 'username', 'email', 'password1', 'password2']
# 
# 
# class RoomForm(ModelForm):
#     class Meta:
#         model = Room
#         fields = '__all__'
#         exclude = ['host', 'participants']
# 
# 
# class UserForm(ModelForm):
#     class Meta:
#         model = User
#         fields = ['avatar', 'name', 'username', 'email', 'bio']