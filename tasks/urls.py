from django.urls import path
from . import views
from .views import tasks_list_view, create_task

urlpatterns = [
    path('', tasks_list_view, name='tasks_list'),
    path('create/', create_task, name='create_task'),
    path('change-status/<int:task_id>/', views.change_task_status, name='change_task_status'),

    # ELIMINAR TAREA
    path('delete/<int:task_id>/', views.delete_task, name='delete_task'),
]