from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Project


# ---------------- LISTA DE PROYECTOS ----------------
@login_required
def projects_list_view(request):

    if not request.user.organization:
        return render(request, 'projects/projects_list.html', {
            'error': 'No tienes organización asignada'
        })

    projects = Project.objects.filter(
        organization=request.user.organization
    ).order_by('-created_at')

    return render(request, 'projects/projects_list.html', {
        'projects': projects
    })


# ---------------- CREAR PROYECTO ----------------
@login_required
def create_project(request):

    #  SOLO MANAGER
    if not request.user.is_manager:
        return redirect('dashboard')

    if not request.user.organization:
        return redirect('dashboard')

    if request.method == 'POST':
        name = request.POST.get('name')
        description = request.POST.get('description')
        status = request.POST.get('status')
        start_date = request.POST.get('start_date')
        end_date = request.POST.get('end_date')

        if not name:
            return render(request, 'projects/create_project.html', {
                'error': 'El nombre es obligatorio'
            })

        Project.objects.create(
            name=name,
            description=description,
            status=status if status else 'active',
            start_date=start_date if start_date else None,
            end_date=end_date if end_date else None,
            organization=request.user.organization
        )

        return redirect('projects_list')

    return render(request, 'projects/create_project.html')