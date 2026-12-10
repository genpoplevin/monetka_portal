from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from cabinet.models import HRRequest
from knowledge.models import Article, ArticleReadLog


def login_view(request):
    error = None
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        error = 'Неверный логин или пароль. Попробуйте снова.'
    return render(request, 'login.html', {'error': error})


def logout_view(request):
    logout(request)
    return redirect('login')


@login_required
def dashboard_view(request):
    active_requests = (
        HRRequest.objects
        .filter(employee=request.user)
        .exclude(status='done')
        .count()
    )
    read_ids = (
        ArticleReadLog.objects
        .filter(employee=request.user)
        .values_list('article_id', flat=True)
    )
    unread_mandatory = (
        Article.objects
        .filter(is_mandatory=True)
        .exclude(id__in=read_ids)
        .count()
    )
    return render(request, 'dashboard.html', {
        'active_requests': active_requests,
        'unread_mandatory': unread_mandatory,
    })
