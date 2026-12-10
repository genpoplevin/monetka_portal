from django.db import models
from core.models import Employee


class Category(models.Model):
    code = models.CharField(
        'Шифр рубрики',
        max_length=10
    )
    title = models.CharField(
        'Название рубрики',
        max_length=100
    )

    def __str__(self):
        return f"{self.code} {self.title}"


class Article(models.Model):
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name='articles'
    )
    title = models.CharField(
        'Заголовок регламента',
        max_length=255
    )
    content = models.TextField('Текст инструкции')
    is_mandatory = models.BooleanField(
        'Обязательно для изучения',
        default=False
    )
    updated_at = models.DateTimeField(
        'Дата обновления',
        auto_now=True
    )

    def __str__(self):
        return self.title


class ArticleReadLog(models.Model):
    employee = models.ForeignKey(
        Employee,
        on_delete=models.CASCADE
    )
    article = models.ForeignKey(
        Article,
        on_delete=models.CASCADE
    )
    read_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('employee', 'article')
