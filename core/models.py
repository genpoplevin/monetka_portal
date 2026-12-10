from django.db import models
from django.contrib.auth.models import AbstractUser


class Department(models.Model):
    code = models.CharField(
        'Код подразделения',
        max_length=15,
        unique=True
    )
    name = models.CharField(
        'Наименование',
        max_length=150
    )
    parent = models.ForeignKey(
        'self',
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='children',
        verbose_name='Вышестоящее подразделение'
    )
    address = models.CharField(
        'Адрес',
        max_length=255,
        blank=True
    )

    class Meta:
        verbose_name = 'Подразделение'
        verbose_name_plural = 'Подразделения'

    def __str__(self):
        return f"{self.name} ({self.code})"


class Position(models.Model):
    ROLE_CHOICES = [
        ('employee', 'Линейный сотрудник'),
        ('director', 'Директор магазина'),
        ('hr', 'Специалист КДП'),
        ('moderator', 'Модератор Базы знаний'),
        ('admin', 'Администратор ИС'),
    ]
    code = models.CharField(
        'Код должности',
        max_length=10,
        unique=True
    )
    title = models.CharField(
        'Название должности',
        max_length=100
    )
    role_type = models.CharField(
        'Роль доступа',
        max_length=20,
        choices=ROLE_CHOICES,
        default='employee'
    )

    class Meta:
        verbose_name = 'Должность'
        verbose_name_plural = 'Должности'

    def __str__(self):
        return self.title


class Employee(AbstractUser):
    username = models.CharField(
        'Логин (табельный номер)',
        max_length=20,
        unique=True
    )
    full_name = models.CharField(
        'ФИО',
        max_length=150
    )
    department = models.ForeignKey(
        Department,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='employees',
        verbose_name='Подразделение'
    )
    position = models.ForeignKey(
        Position,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name='Должность'
    )
    phone = models.CharField(
        'Контактный телефон',
        max_length=20,
        blank=True
    )
    vacation_days = models.DecimalField(
        'Остаток дней отпуска',
        max_digits=5,
        decimal_places=1,
        default=14.0
    )

    class Meta:
        verbose_name = 'Сотрудник'
        verbose_name_plural = 'Сотрудники'

    def __str__(self):
        return f"{self.full_name} ({self.username})"
