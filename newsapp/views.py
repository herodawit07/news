from django.shortcuts import render

# Create your views here.

from django.shortcuts import render, redirect, get_object_or_404
from .models import News

# Home page: latest 5 news
def home(request):
    news_items = News.objects.all().order_by('-created_at')[:5]
    return render(request, 'home.html', {'news_items': news_items})

def about(request):
    return render(request, 'about.html')

def contact(request):
    return render(request, 'contact.html')

# CRUD for news
def news_list(request):
    news_items = News.objects.all()
    return render(request, 'news_list.html', {'news_items': news_items})

def news_detail(request, id):
    news = get_object_or_404(News, id=id)
    return render(request, 'news_detail.html', {'news': news})

def news_create(request):
    if request.method == "POST":
        title = request.POST.get('title')
        content = request.POST.get('content')
        author = request.POST.get('author')
        image = request.FILES.get('image')
        News.objects.create(title=title, content=content, author=author, image=image)
        return redirect('news_list')
    return render(request, 'news_create.html')

def news_update(request, id):
    news = get_object_or_404(News, id=id)
    if request.method == "POST":
        news.title = request.POST.get('title', news.title)
        news.content = request.POST.get('content', news.content)
        news.author = request.POST.get('author', news.author)
        if request.FILES.get('image'):
            news.image = request.FILES.get('image')
        news.save()
        return redirect('news_list')
    return render(request, 'news_create.html', {'news': news})

def news_delete(request, id):
    news = get_object_or_404(News, id=id)
    news.delete()
    return redirect('news_list')