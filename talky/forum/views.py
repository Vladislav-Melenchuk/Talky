from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404, redirect

from .models import Category, Post, Comment
from .forms import CategoryForm, PostForm, CommentForm


def categories_page(request):
    categories = Category.objects.all()
    return render(request, "forum/categories.html", {"categories": categories})


def category_detail(request, slug):
    category = get_object_or_404(Category, slug=slug)
    posts = category.posts.all()
    return render(
        request,
        "forum/category_detail.html",
        {"category": category, "posts": posts},
    )


def posts_page(request):
    posts = Post.objects.select_related("author", "category").all()
    return render(request, "forum/posts.html", {"posts": posts})


def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    comments = post.comments.select_related("author").all()

    if request.method == "POST":
        # Любые действия с постом/комментами требуют авторизации
        if not request.user.is_authenticated:
            return redirect("login")

        # Лайк поста
        if "like_post" in request.POST:
            if request.user in post.likes.all():
                post.likes.remove(request.user)
            else:
                post.likes.add(request.user)
            return redirect("post_detail", pk=post.pk)

        # Удаление поста
        if "delete_post" in request.POST:
            if request.user == post.author or request.user.is_staff:
                category_slug = post.category.slug
                post.delete()
                return redirect("category_detail", slug=category_slug)
            return redirect("post_detail", pk=post.pk)

        # Лайк комментария
        if "like_comment" in request.POST:
            comment_id = request.POST.get("comment_id")
            comment = get_object_or_404(Comment, pk=comment_id, post=post)
            if request.user in comment.likes.all():
                comment.likes.remove(request.user)
            else:
                comment.likes.add(request.user)
            return redirect("post_detail", pk=post.pk)

        # Удаление комментария
        if "delete_comment" in request.POST:
            comment_id = request.POST.get("comment_id")
            comment = get_object_or_404(Comment, pk=comment_id, post=post)
            if request.user == comment.author or request.user.is_staff:
                comment.delete()
            return redirect("post_detail", pk=post.pk)

        # Добавление нового комментария
        form = CommentForm(request.POST)
        if form.is_valid():
            new_comment = form.save(commit=False)
            new_comment.post = post
            new_comment.author = request.user
            new_comment.save()
            return redirect("post_detail", pk=post.pk)
    else:
        form = CommentForm()

    return render(
        request,
        "forum/post_detail.html",
        {
            "post": post,
            "comments": comments,
            "comment_form": form,
        },
    )


@login_required(login_url="register")
def category_create(request):
    if request.method == "POST":
        form = CategoryForm(request.POST, request.FILES)
        if form.is_valid():
            category = form.save()
            return redirect("category_detail", slug=category.slug)
    else:
        form = CategoryForm()

    return render(request, "forum/category_create.html", {"form": form})


@login_required(login_url="login")
def post_create(request, slug):
    """
    Создание поста в конкретной категории.
    """
    category = get_object_or_404(Category, slug=slug)

    if request.method == "POST":
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.category = category
            post.author = request.user
            post.save()
            return redirect("post_detail", pk=post.pk)
    else:
        form = PostForm()

    return render(
        request,
        "forum/post_create.html",
        {"form": form, "category": category},
    )


@login_required
def category_delete(request, slug):
    category = get_object_or_404(Category, slug=slug)
    if request.method == "POST":
        # Кто может удалять категорию — здесь пусть только staff
        if request.user.is_staff:
            category.delete()  # посты и комментарии удалятся каскадом
            return redirect("categories_page")
        messages.error(request, "У вас нет прав на удаление категории.")
        return redirect("category_detail", slug=slug)

    return redirect("category_detail", slug=slug)
