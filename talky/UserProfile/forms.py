from django import forms
from django.contrib.auth.models import User
from Auth.models import Profile


class UserEditForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ["username", "first_name", "last_name", "email"]
        labels = {
            "username": "Никнейм",
            "first_name": "Имя",
            "last_name": "Фамилия",
            "email": "Email",
        }


class ProfileEditForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ["birth_date", "avatar"]
        labels = {
            "birth_date": "Дата рождения",
            "avatar": "Аватар",
        }
        widgets = {
            "birth_date": forms.DateInput(attrs={"type": "date"}),
        }
