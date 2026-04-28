from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from tasks.models import Task
from django.utils import timezone
from django.db.models import Count, Q
from projects.models import Project


@login_required
def dashboard_view(request):

    if not request.user.organization:
        return render(request, 'dashboard/dashboard.html', {
            'error': 'No tienes organización asignada'
        })

    #  FILTRO BASE
    if request.user.is_manager:
        tasks = Task.objects.filter(
            organization=request.user.organization
        )
    else:
        tasks = Task.objects.filter(
            assignee=request.user
        )

    # =============================
    #  FILTRO POR PROYECTO
    # =============================
    project_id = request.GET.get('project')

    if project_id:
        tasks = tasks.filter(project_id=project_id)

    # =============================
    # MÉTRICAS
    # =============================
    total_tasks = tasks.count()
    completed_tasks = tasks.filter(status='completed').count()
    pending_tasks = tasks.filter(status='pending').count()
    progress_tasks = tasks.filter(status='progress').count()

    #  % completado
    completion_rate = 0
    if total_tasks > 0:
        completion_rate = round((completed_tasks / total_tasks) * 100)

    #  atrasadas
    overdue_tasks = tasks.filter(
        due_date__lt=timezone.now().date(),
        status__in=['pending', 'progress']
    ).count()

    #  prioridades
    priority_data = tasks.values('priority').annotate(total=Count('id'))

    #  rendimiento equipo (solo manager)
    employee_performance = None
    if request.user.is_manager:
        employee_performance = tasks.values(
            'assignee__username'
        ).annotate(
            total=Count('id'),
            completed=Count('id', filter=Q(status='completed'))
        )

    # últimas tareas
    recent_tasks = tasks.order_by('-created_at')[:5]

    # 📁 proyectos (para filtro UI)
    projects = Project.objects.filter(
        organization=request.user.organization
    )

    context = {
        'tasks': recent_tasks,

        'total_tasks': total_tasks,
        'completed_tasks': completed_tasks,
        'pending_tasks': pending_tasks,
        'progress_tasks': progress_tasks,

        'completion_rate': completion_rate,
        'overdue_tasks': overdue_tasks,
        'priority_data': priority_data,
        'employee_performance': employee_performance,

        'projects': projects,
        'selected_project': project_id
    }

    return render(request, 'dashboard/dashboard.html', context)