from django.urls import path
from .views import edit_profile, CustomPasswordChangeView
from . import views

urlpatterns = [
    path("", views.profile_view, name="profile"),   # если у тебя уже есть, оставляем
    path("edit/", edit_profile, name="edit_profile"),
    path("change-password/", CustomPasswordChangeView.as_view(), name="change_password"),
]
