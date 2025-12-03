from datetime import datetime
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.shortcuts import redirect, render
import re


# ===========================
#     LOGIN
# ===========================
def login_view(request):
    errors = {}
    form_data = {"username": ""}

    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")

        form_data["username"] = username

        if not username:
            errors["username"] = "Введите никнейм."

        if not password:
            errors["password"] = "Введите пароль."

        if not errors:
            user = authenticate(request, username=username, password=password)

            if user:
                login(request, user)
                return redirect("profile")

            errors["username"] = "Неверный никнейм или пароль."
            errors["password"] = "Неверный никнейм или пароль."

    return render(request, "Auth/auth.html", {
        "active_tab": "login",
        "errors": errors,
        "form_data": form_data,
    })

# ===========================
#     REGISTER
# ===========================
def register_view(request):
    errors = {}
    form_data = {"first_name": "", "last_name": "", "username": "", "email": "", "birth_date": ""}

    if request.method == "POST":
        first = request.POST.get("first_name", "").strip()
        last = request.POST.get("last_name", "").strip()
        username = request.POST.get("username", "").strip()
        email = request.POST.get("email", "").strip()
        birth_raw = request.POST.get("birth_date")
        pwd1 = request.POST.get("password1")
        pwd2 = request.POST.get("password2")

        form_data = {
            "first_name": first,
            "last_name": last,
            "username": username,
            "email": email,
            "birth_date": birth_raw,
        }

      
        if not first:
            errors["first_name"] = "Введите имя."
        if not last:
            errors["last_name"] = "Введите фамилию."

        if not username:
            errors["username"] = "Введите никнейм."
        elif User.objects.filter(username=username).exists():
            errors["username"] = "Никнейм уже занят."

        if not email:
            errors["email"] = "Введите email."
        elif not re.match(r"[^@]+@[^@]+\.[^@]+", email):
            errors["email"] = "Некорректный email."
        elif User.objects.filter(email=email).exists():
            errors["email"] = "Email уже используется."

        if len(pwd1) < 6:
            errors["password1"] = "Минимум 6 символов."
        if pwd1 != pwd2:
            errors["password2"] = "Пароли не совпадают."


        if not errors:
            user = User.objects.create_user(
                username=username,
                email=email,
                password=pwd1,
                first_name=first,
                last_name=last,
            )

            if birth_raw:
                try:
                    user.profile.birth_date = datetime.strptime(birth_raw, "%Y-%m-%d")
                    user.profile.save()
                except:
                    pass

            login(request, user)
            return redirect("profile")

    return render(request, "Auth/auth.html", {
        "active_tab": "register",
        "errors": errors,
        "form_data": form_data
    })

# ===========================
#     LOGOUT
# ===========================
def logout_view(request):
    logout(request)
    return redirect("login")
