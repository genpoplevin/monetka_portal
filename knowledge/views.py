from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from .models import Category, Article, ArticleReadLog
from core.models import Employee


@login_required
def knowledge_list(request):
    query = request.GET.get('q', '').strip()
    cat_id = request.GET.get('category')
    articles = Article.objects.select_related('category').all()

    if query:
        articles = articles.filter(
            Q(title__icontains=query)
            | Q(content__icontains=query)
        )
    if cat_id:
        articles = articles.filter(category_id=cat_id)

    categories = Category.objects.all()
    read_ids = set(
        ArticleReadLog.objects
        .filter(employee=request.user)
        .values_list('article_id', flat=True)
    )

    return render(request, 'knowledge/list.html', {
        'articles': articles,
        'categories': categories,
        'query': query,
        'selected_cat': int(cat_id) if cat_id else None,
        'read_ids': read_ids,
    })


@login_required
def knowledge_detail(request, pk):
    article = get_object_or_404(Article, pk=pk)
    if request.method == 'POST':
        (
            ArticleReadLog.objects
            .get_or_create(employee=request.user, article=article)
        )
        return redirect('knowledge_detail', pk=pk)

    is_read = (
        ArticleReadLog.objects
        .filter(employee=request.user, article=article)
        .exists()
    )
    return render(request, 'knowledge/detail.html', {
        'article': article,
        'is_read': is_read,
    })


@login_required
def knowledge_manage(request):
    if request.method == 'POST':
        cat_id = request.POST.get('category')
        title = request.POST.get('title', '').strip()
        content = request.POST.get('content', '').strip()
        is_mandatory = request.POST.get('is_mandatory') == 'on'

        if cat_id and title and content:
            Article.objects.create(
                category_id=cat_id,
                title=title,
                content=content,
                is_mandatory=is_mandatory
            )
            return redirect('knowledge_manage')

    categories = Category.objects.all()
    mandatory_articles = Article.objects.filter(is_mandatory=True)
    # Формируем отчет по ознакомлению для сотрудников текущего подразделения (или всех магазинов)
    employees = Employee.objects.select_related(
        'department',
        'position'
    ).filter(is_superuser=False)
    total_mandatory = mandatory_articles.count()

    report_rows = []
    for emp in employees:
        read_count = ArticleReadLog.objects.filter(
            employee=emp,
            article__in=mandatory_articles
        ).count()
        pct = int(
            read_count
            * 100
            / total_mandatory
        ) if total_mandatory > 0 else 100
        report_rows.append({
            'employee': emp,
            'read_count': read_count,
            'total_mandatory': total_mandatory,
            'pct': pct,
        })

    return render(request, 'knowledge/manage.html', {
        'categories': categories,
        'report_rows': report_rows,
    })
