from django import forms
from .models import Category, Post, Comment


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ["title", "description", "image"]
        labels = {
            "title": "Название категории",
            "description": "Описание",
            "image": "Изображение категории",
        }


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ["title", "text"]
        labels = {
            "title": "Заголовок",
            "text": "Текст поста",
        }
        widgets = {
            "text": forms.Textarea(attrs={"rows": 4}),
        }


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ["text"]
        labels = {"text": "Комментарий"}
        widgets = {
            "text": forms.Textarea(attrs={"rows": 3}),
        }
