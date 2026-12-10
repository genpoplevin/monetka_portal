from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import HRRequest, Payslip
from .forms import HRRequestForm


@login_required
def cabinet_index(request):
    if request.method == 'POST':
        form = HRRequestForm(request.POST)
        if form.is_valid():
            req = form.save(commit=False)
            # Проверка остатка дней отпуска (алгоритм п. 2.3.4)
            if req.req_type == 'vacation':
                try:
                    days = float(
                        ''
                        .join(
                            c for c
                            in req.period_or_days
                            if c.isdigit()
                            or c == '.'
                        )
                    )
                    if days > float(request.user.vacation_days):
                        messages.error(
                            request,
                            f'Недостаточно дней отпуска! '
                            f'Доступно: {request.user.vacation_days} дн.'
                        )
                        return redirect('cabinet_index')
                except ValueError:
                    pass
            req.employee = request.user
            req.save()
            messages.success(
                request,
                f'Заявка {req.req_number} успешно создана и передана в 1С:ЗУП!'
            )
            return redirect('cabinet_index')
    else:
        form = HRRequestForm()

    payslips = Payslip.objects.filter(employee=request.user)
    requests_list = HRRequest.objects.filter(employee=request.user)
    return render(request, 'cabinet/index.html', {
        'form': form,
        'payslips': payslips,
        'requests_list': requests_list,
    })
