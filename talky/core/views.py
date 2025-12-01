from django.shortcuts import render
from forum.models import Category
from django.contrib.auth.decorators import login_required

def main_page(request):
    categories = Category.objects.all()
    return render(request, 'core/main.html', {"categories": categories})

def about_page(request):
     return render(request, 'core/about.html')
