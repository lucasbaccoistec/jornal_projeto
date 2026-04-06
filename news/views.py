from django.shortcuts import render, get_object_or_404, redirect
from .models import Article
from .forms import CommentForm

def article_list(request):
    articles = Article.objects.all()
    return render(request, 'news/article_list.html', {'articles': articles})

def article_detail(request, article_id):
    article = get_object_or_404(Article, id=article_id)
    return render(request, 'news/article_detail.html', {'article': article})

def article_comments(request, article_id):
    article = get_object_or_404(Article, id=article_id)
    comments = article.comments.all()

    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.article = article
            comment.save()
            return redirect('article_comments', article_id=article.id)
    else:
        form = CommentForm()

    return render(request, 'news/article_comments.html', {
        'article': article,
        'comments': comments,
        'form': form
    })