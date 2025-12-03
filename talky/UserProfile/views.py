from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import UserEditForm, ProfileEditForm, ProfileAvatarForm
from django.contrib.auth.views import PasswordChangeView
from django.urls import reverse_lazy
from .forms import CustomPasswordChangeForm

@login_required
def profile_view(request):
    return render(request, 'UserProfile/profile.html')

@login_required
def edit_profile(request):
    user = request.user
    profile = user.profile

    if request.method == "POST":
        user_form = UserEditForm(request.POST, instance=user)
        profile_form = ProfileEditForm(
            request.POST, request.FILES, instance=profile
        )

        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            return redirect("profile")

    else:
        user_form = UserEditForm(instance=user)
        profile_form = ProfileEditForm(instance=profile)

    return render(request, "UserProfile/edit_profile.html", {
        "user_form": user_form,
        "profile_form": profile_form,
    })


@login_required
def edit_avatar(request):
    user = request.user
    profile = user.profile
    if request.method == 'POST':
        form = ProfileAvatarForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('profile')
    else:
        form = ProfileAvatarForm(instance=profile)

    return render(request, 'UserProfile/edit_avatar.html', { 'form': form })


class CustomPasswordChangeView(PasswordChangeView):
    template_name = "UserProfile/change_password.html"
    success_url = reverse_lazy("profile")

class CustomPasswordChangeView(PasswordChangeView):
    template_name = "UserProfile/change_password.html"
    form_class = CustomPasswordChangeForm
    success_url = reverse_lazy("profile")
