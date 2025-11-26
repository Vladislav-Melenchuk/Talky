from datetime import datetime

from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.shortcuts import redirect, render


def login_view(request):
    """
    Авторизация пользователя.
    Использует шаблон Auth/auth.html и вкладку 'login'.
    """
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("profile")
        else:
            messages.error(request, "Неверный логин или пароль.")

    # При GET или ошибке просто показываем форму логина
    return render(request, "Auth/auth.html", {"active_tab": "login"})


def register_view(request):
    """
    Регистрация нового пользователя.
    Использует шаблон Auth/auth.html и вкладку 'register'.
    """
    if request.method == "POST":
        first_name = request.POST.get("first_name", "").strip()
        last_name = request.POST.get("last_name", "").strip()
        username = request.POST.get("username", "").strip()
        email = request.POST.get("email", "").strip()
        birth_date_raw = request.POST.get("birth_date") or None
        password1 = request.POST.get("password1")
        password2 = request.POST.get("password2")

        # Простые проверки
        if password1 != password2:
            messages.error(request, "Пароли не совпадают.")
            return render(request, "Auth/auth.html", {"active_tab": "register"})

        if User.objects.filter(username=username).exists():
            messages.error(request, "Пользователь с таким никнеймом уже существует.")
            return render(request, "Auth/auth.html", {"active_tab": "register"})

        if User.objects.filter(email=email).exists():
            messages.error(request, "Пользователь с таким e-mail уже существует.")
            return render(request, "Auth/auth.html", {"active_tab": "register"})

        # Создаём пользователя
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password1,
            first_name=first_name,
            last_name=last_name,
        )

        # Профиль создаётся сигналом, но дату рождения можем записать здесь
        if birth_date_raw:
            try:
                birth_date = datetime.strptime(birth_date_raw, "%Y-%m-%d").date()
                # Профиль должен быть создан сигналом сразу после User.save()
                if hasattr(user, "profile"):
                    user.profile.birth_date = birth_date
                    user.profile.save()
            except ValueError:
                # Если дата в кривом формате — просто игнорируем
                pass

        login(request, user)
        return redirect("profile")

    # При GET — просто показываем форму регистрации
    return render(request, "Auth/auth.html", {"active_tab": "register"})


def logout_view(request):
    logout(request)
    return redirect("login")
