from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from users.models import User
from .models import Task
from projects.models import Project


# ---------------- DASHBOARD ----------------
@login_required
def dashboard_view(request):

    if not request.user.organization:
        return render(request, 'dashboard/dashboard.html', {
            'error': 'No tienes organización asignada'
        })

    project_id = request.GET.get('project')

    if request.user.is_manager:
        tasks = Task.objects.filter(
            organization=request.user.organization
        )
    else:
        tasks = Task.objects.filter(
            assignee=request.user
        )

    if project_id:
        tasks = tasks.filter(project_id=project_id)

    total_tasks = tasks.count()
    pending_tasks = tasks.filter(status='pending').count()
    progress_tasks = tasks.filter(status='progress').count()
    completed_tasks = tasks.filter(status='completed').count()

    projects = Project.objects.filter(
        organization=request.user.organization
    )

    context = {
        'tasks': tasks[:5],
        'projects': projects,
        'selected_project': project_id,

        'total_tasks': total_tasks,
        'pending_tasks': pending_tasks,
        'progress_tasks': progress_tasks,
        'completed_tasks': completed_tasks,
    }

    return render(request, 'dashboard/dashboard.html', context)


# ---------------- LISTA DE TAREAS ----------------
@login_required
def tasks_list_view(request):

    query = request.GET.get('q')
    project_id = request.GET.get('project')

    if request.user.is_manager:
        tasks = Task.objects.filter(
            organization=request.user.organization
        )
    else:
        tasks = Task.objects.filter(
            assignee=request.user
        )

    if query:
        tasks = tasks.filter(title__icontains=query)

    if project_id:
        tasks = tasks.filter(project_id=project_id)

    projects = Project.objects.filter(
        organization=request.user.organization
    )

    return render(request, 'tasks/tasks_list.html', {
        'tasks': tasks,
        'projects': projects,
        'selected_project': project_id
    })


# ---------------- CREAR TAREA ----------------
@login_required
def create_task(request):

    if not request.user.is_manager:
        return redirect('dashboard')

    if not request.user.organization:
        return render(request, 'dashboard/dashboard.html', {
            'error': 'No tienes una organización asignada'
        })

    employees = User.objects.filter(
        role='employee',
        organization=request.user.organization
    )

    projects = Project.objects.filter(
        organization=request.user.organization
    )

    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        assignee_id = request.POST.get('assignee')
        priority = request.POST.get('priority')
        due_date = request.POST.get('due_date')
        project_id = request.POST.get('project')

        if not title or not assignee_id:
            return render(request, 'tasks/create_task.html', {
                'employees': employees,
                'projects': projects,
                'error': 'Faltan datos obligatorios'
            })

        try:
            assignee = User.objects.get(
                id=assignee_id,
                organization=request.user.organization
            )

            project = None
            if project_id:
                project = Project.objects.get(
                    id=project_id,
                    organization=request.user.organization
                )

        except User.DoesNotExist:
            return render(request, 'tasks/create_task.html', {
                'employees': employees,
                'projects': projects,
                'error': 'Empleado inválido'
            })

        except Project.DoesNotExist:
            project = None

        Task.objects.create(
            title=title,
            description=description,
            assignee=assignee,
            priority=priority,
            due_date=due_date if due_date else None,
            project=project,
            organization=request.user.organization
        )

        return redirect('tasks_list')

    return render(request, 'tasks/create_task.html', {
        'employees': employees,
        'projects': projects
    })


# ---------------- CAMBIAR ESTADO ----------------
@login_required
def change_task_status(request, task_id):

    task = get_object_or_404(Task, id=task_id)

    if request.user != task.assignee and not request.user.is_manager:
        return redirect('tasks_list')

    new_status = request.POST.get('status')

    if new_status in ['pending', 'progress', 'completed']:
        task.status = new_status
        task.save()

    return redirect('tasks_list')


# ----------------  ELIMINAR TAREA ----------------
@login_required
def delete_task(request, task_id):

    task = get_object_or_404(Task, id=task_id)

    #  SOLO MANAGER Y MISMA ORGANIZACIÓN
    if not request.user.is_manager or task.organization != request.user.organization:
        return redirect('tasks_list')

    if request.method == 'POST':
        task.delete()

    return redirect('tasks_list')