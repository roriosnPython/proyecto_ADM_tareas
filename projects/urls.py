from django.urls import path
from . import views

urlpatterns = [
    path('', views.projects_list_view, name='projects_list'),
    path('create/', views.create_project, name='create_project'),
]