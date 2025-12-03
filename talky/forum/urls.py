from django.urls import path
from . import views

urlpatterns = [
    path("categories/", views.categories_page, name="categories_page"),
    path("category/create/", views.category_create, name="category_create"),
    path("category/<slug:slug>/", views.category_detail, name="category_detail"),
    path("category/<slug:slug>/delete/", views.category_delete, name="category_delete"),
    path(
        "category/<slug:slug>/post/create/",
        views.post_create,
        name="post_create",
    ),
    path("posts/", views.posts_page, name="posts_page"),
    path("post/<int:pk>/", views.post_detail, name="post_detail"),
]
