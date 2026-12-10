import random
from datetime import datetime
from django.db import models
from core.models import Employee


class HRRequest(models.Model):
    TYPE_CHOICES = [
        ('2ndfl', 'Справка по форме 2-НДФЛ'),
        ('work_cert', 'Справка с места работы'),
        ('labor_book', 'Копия трудовой книжки'),
        ('vacation', 'Заявление на ежегодный отпуск'),
    ]
    STATUS_CHOICES = [
        ('new', 'Передано в 1С:ЗУП'),
        ('in_progress', 'В работе у специалиста КДП'),
        ('done', 'Готово к получению'),
    ]
    employee = models.ForeignKey(
        Employee,
        on_delete=models.CASCADE,
        related_name='requests'
    )
    req_number = models.CharField(
        'Номер заявки',
        max_length=20,
        unique=True,
        blank=True
    )
    req_type = models.CharField(
        'Тип документа',
        max_length=50,
        choices=TYPE_CHOICES
    )
    period_or_days = models.CharField(
        'Период / Кол-во дней',
        max_length=50,
        blank=True
    )
    comment = models.TextField(
        'Комментарий',
        blank=True
    )
    status = models.CharField(
        'Статус',
        max_length=20,
        choices=STATUS_CHOICES,
        default='new'
    )
    created_at = models.DateTimeField(
        'Дата создания',
        auto_now_add=True
    )

    def save(self, *args, **kwargs):
        if not self.req_number:
            year = datetime.now().year
            rand_num = random.randint(100000, 999999)
            self.req_number = f"REQ-{year}-{rand_num}"
        super().save(*args, **kwargs)

    class Meta:
        ordering = ['-created_at']


class Payslip(models.Model):
    employee = models.ForeignKey(
        Employee,
        on_delete=models.CASCADE,
        related_name='payslips'
    )
    period_title = models.CharField(
        'Расчетный период',
        max_length=50
    )
    accrued_amount = models.DecimalField(
        'Начислено, руб.',
        max_digits=10,
        decimal_places=2
    )
    net_amount = models.DecimalField(
        'К выплате, руб.',
        max_digits=10,
        decimal_places=2
    )

    class Meta:
        ordering = ['-id']
