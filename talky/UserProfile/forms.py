from django import forms
from django.contrib.auth.models import User
from Auth.models import Profile
from django.contrib.auth.forms import PasswordChangeForm
from django import forms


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
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Никнейм'}),
            'first_name': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Имя'}),
            'last_name': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Фамилия'}),
            'email': forms.EmailInput(attrs={'class': 'form-input', 'placeholder': 'Email'}),
        }


class ProfileEditForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ["birth_date"]
        labels = {
            "birth_date": "Дата рождения",
        }
        widgets = {
            "birth_date": forms.DateInput(attrs={"type": "date", 'class': 'form-input'}),
        }


class ProfileAvatarForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ["avatar"]
        labels = {"avatar": "Аватар"}
        class SilentClearableFileInput(forms.ClearableFileInput):
            clear_checkbox_label = ""
        widgets = {"avatar": SilentClearableFileInput(attrs={"accept": "image/*"})}

    def clean_avatar(self):
        avatar = self.cleaned_data.get('avatar')
        if not avatar:
            return avatar
        max_size = 2 * 1024 * 1024  # 2 MB
        if hasattr(avatar, 'size') and avatar.size > max_size:
            raise forms.ValidationError('Размер файла не должен превышать 2 МБ.')
        return avatar

class CustomPasswordChangeForm(PasswordChangeForm):
    old_password = forms.CharField(
        label="Текущий пароль",
        strip=False,
        widget=forms.PasswordInput(
            attrs={
                "autocomplete": "current-password",
                "class": "form-input",
                "placeholder": "Введите текущий пароль"
            }
        ),
    )

    new_password1 = forms.CharField(
        label="Новый пароль",
        strip=False,
        widget=forms.PasswordInput(
            attrs={
                "autocomplete": "new-password",
                "class": "form-input",
                "placeholder": "Введите новый пароль"
            }
        ),
        help_text="""
        <ul class="password-rules">
            <li>Пароль должен содержать минимум 8 символов.</li>
            <li>Пароль не должен быть слишком похож на личные данные.</li>
            <li>Пароль не должен быть слишком распространённым.</li>
            <li>Пароль не должен состоять только из цифр.</li>
        </ul>
        """
    )

    new_password2 = forms.CharField(
        label="Повторите пароль",
        strip=False,
        widget=forms.PasswordInput(
            attrs={
                "autocomplete": "new-password",
                "class": "form-input",
                "placeholder": "Повторите новый пароль"
            }
        ),
        help_text="Введите тот же пароль ещё раз для подтверждения."
    )
