from core.models import Department


def build_department_tree():
    """
    Построение иерархии подразделений итеративным методом O(N) без рекурсии.
    """
    all_depts = list(
        Department.objects
        .prefetch_related('employees__position')
        .all()
    )
    nodes = {}
    roots = []

    for dept in all_depts:
        nodes[dept.id] = {
            'obj': dept,
            'children': []
        }

    for dept in all_depts:
        node = nodes[dept.id]
        if dept.parent_id and dept.parent_id in nodes:
            nodes[dept.parent_id]['children'].append(node)
        else:
            roots.append(node)

    return roots
