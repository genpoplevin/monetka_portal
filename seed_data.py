import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'monetka_portal.settings')
django.setup()

from core.models import Department, Position, Employee
from cabinet.models import HRRequest, Payslip
from knowledge.models import Category, Article


# 1. Подразделения
hq = Department.objects.create(
    code='OFC-0001',
    name='Центральный офис ТС «Монетка»',
    address='г. Екатеринбург, Сибирский тракт, 12 к.5'
)
div_ural = Department.objects.create(
    code='DIV-URAL',
    name='Дивизион «Урал»',
    parent=hq,
    address='г. Екатеринбург'
)
shop_1042 = Department.objects.create(
    code='MAG-1042',
    name='Магазин № 1042',
    parent=div_ural,
    address='г. Екатеринбург, ул. Белинского, 118'
)
shop_2115 = Department.objects.create(
    code='MAG-2115',
    name='Магазин № 2115',
    parent=div_ural,
    address='г. Екатеринбург, ул. Малышева, 44'
)

# 2. Должности
pos_deputy_dir = Position.objects.create(
    code='00412',
    title='Заместитель директора',
    role_type='employee'
)
pos_dir = Position.objects.create(
    code='00105',
    title='Директор магазина',
    role_type='director'
)
pos_hr = Position.objects.create(
    code='00210',
    title='Ведущий специалист КДП',
    role_type='hr'
)

# 3. Сотрудники
emp1 = Employee.objects.create_user(
    username='00145892',
    password='monetka2026',
    full_name='Иванова Анна Сергеевна',
    department=shop_1042,
    position=pos_deputy_dir,
    phone='+7 (912) 245-18-90',
    vacation_days=14.0
)
Employee.objects.create_user(
    username='00110234',
    password='monetka2026',
    full_name='Смирнов Дмитрий Викторович',
    department=shop_1042,
    position=pos_dir,
    phone='+7 (922) 104-55-12',
    vacation_days=21.0
)
Employee.objects.create_user(
    username='00054120',
    password='monetka2026',
    full_name='Кузнецова Елена Павловна',
    department=hq,
    position=pos_hr,
    phone='+7 (343) 216-19-70 (доб. 4412)',
    vacation_days=18.0
)

# 4. Расчетные листки и заявки
Payslip.objects.create(
    employee=emp1,
    period_title='Ноябрь 2026',
    accrued_amount=54200.00,
    net_amount=47154.00
)
Payslip.objects.create(
    employee=emp1,
    period_title='Октябрь 2026',
    accrued_amount=51800.00,
    net_amount=45066.00
)

HRRequest.objects.create(
    employee=emp1,
    req_number='REQ-2026-008102',
    req_type='work_cert',
    period_or_days='По состоянию на ноябрь 2026',
    status='done'
)

# 5. База знаний
cat1 = Category.objects.create(
    code='01.01',
    title='Кассовая дисциплина'
)
cat2 = Category.objects.create(
    code='02.04',
    title='Планограммы и выкладка'
)

Article.objects.create(
    category=cat1,
    is_mandatory=True,
    title=(
        'Порядок оформления возврата безналичной оплаты на кассе Set Retail 10'
    ),
    content=(
        '1. Запросите у покупателя чек и банковскую карту, которой производилась оплата.\n'
        '2. На кассовом терминале выберите меню «Операции» -> «Возврат по чеку».\n'
        '3. Отсканируйте штрихкод чека и приложите карту покупателя к пин-паду.\n'
        '4. Распечатайте слип-чек возврата и передайте покупателю.')
)
Article.objects.create(
    category=cat2,
    is_mandatory=False,
    title='Стандарты оформления акционных ценников (желтые ценники)',
    content='Акционные ценники печатаются исключительно на желтой термоленте.\n'
            'Замена ценников производится ежедневно до 08:30 утра до открытия торгового зала.'
)

print("Тестовые данные успешно загружены! Логин: 00145892 / Пароль: monetka2026")
