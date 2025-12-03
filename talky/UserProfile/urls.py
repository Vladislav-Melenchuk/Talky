from django.urls import path
from .views import edit_profile, CustomPasswordChangeView, edit_avatar
from . import views

urlpatterns = [
    path("", views.profile_view, name="profile"),   
    path("edit/", edit_profile, name="edit_profile"),
    path("edit/avatar/", edit_avatar, name="edit_avatar"),
    path("change-password/", CustomPasswordChangeView.as_view(), name="change_password"),
]
