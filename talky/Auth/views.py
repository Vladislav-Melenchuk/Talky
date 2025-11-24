from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from django.contrib import messages

def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        try:
            username = User.objects.get(email=email).username
        except User.DoesNotExist:
            messages.error(request, "Пользователь не найден.")
            return render(request, 'Auth/auth.html')

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect('/')  
        else:
            messages.error(request, "Неверный пароль.")

    return render(request, 'Auth/auth.html')


def register_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')

        if password1 != password2:
            messages.error(request, "Пароли не совпадают.")
            return render(request, 'Auth/auth.html')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Имя пользователя занято.")
            return render(request, 'Auth/auth.html')

        if User.objects.filter(email=email).exists():
            messages.error(request, "Почта уже зарегистрирована.")
            return render(request, 'Auth/auth.html')

        user = User.objects.create_user(username=username, email=email, password=password1)
        login(request, user)
        return redirect('/')

    return render(request, 'Auth/auth.html')
