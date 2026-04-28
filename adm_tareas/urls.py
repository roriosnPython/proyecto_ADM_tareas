from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('app.urls')),  # 👈 LANDING
    path('login/', include('users.urls')),  
    path('dashboard/', include('dashboard.urls')),
    path('tasks/', include('tasks.urls')),
    path('projects/', include('projects.urls')),
]