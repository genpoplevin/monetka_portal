from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from core.models import Department, Employee
from .services import build_department_tree


@login_required
def structure_tree(request):
    tree = build_department_tree()
    dept_id = request.GET.get('dept')
    search_q = request.GET.get('q', '').strip()

    selected_dept = None
    employees = []

    if search_q:
        employees = (
            Employee.objects
            .select_related('department', 'position')
            .filter(
                Q(full_name__icontains=search_q) |
                Q(position__title__icontains=search_q) |
                Q(department__name__icontains=search_q)
            )
        )
    elif dept_id:
        selected_dept = get_object_or_404(Department, pk=dept_id)
        employees = selected_dept.employees.select_related('position').all()
    elif request.user.department:
        selected_dept = request.user.department
        employees = selected_dept.employees.select_related('position').all()

    return render(request, 'structure/tree.html', {
        'tree': tree,
        'selected_dept': selected_dept,
        'employees': employees,
        'search_q': search_q,
    })
